#!/usr/bin/env python3
"""Genera los episodios del podcast de estudio a partir de los guiones.

Uso:
    python generar_audio.py                 # todos los guiones de guiones/
    python generar_audio.py 01              # solo los guiones que empiezan con "01"
    python generar_audio.py guiones/03_entrevista_psicologica.md

Cada línea del guion que empieza con "SOFIA:" o "TOMAS:" se sintetiza con edge-tts.
Entre líneas se insertan 0,4 s de silencio; si la línea termina con [PAUSA]
(preguntas tipo prueba), se insertan 5 s. Todo se une con ffmpeg en audio/NN_titulo.mp3.
Requisitos: pip install edge-tts, y ffmpeg en el PATH.
"""
import asyncio
import hashlib
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

import edge_tts

BASE = Path(__file__).resolve().parent
GUIONES = BASE / "guiones"
AUDIO = BASE / "audio"
CACHE = BASE / ".cache_tts"  # segmentos ya generados (no se suben al repo)

VOCES = {"SOFIA": "es-CL-CatalinaNeural", "TOMAS": "es-CL-LorenzoNeural"}
SILENCIO_LINEA = 0.4
SILENCIO_PAUSA = 5.0
MARCA_PAUSA = "[PAUSA]"
SR = 24000  # frecuencia de muestreo de trabajo
PARALELO = 4
REINTENTOS = 4
# Si hay un proxy HTTPS configurado (p. ej. en entornos corporativos o en la nube), edge-tts lo usa.
PROXY = os.environ.get("HTTPS_PROXY") or os.environ.get("https_proxy")

LINEA_RE = re.compile(r"^(SOFIA|TOMAS):\s*(.+)$")


def leer_guion(ruta: Path):
    """Devuelve una lista de (voz, texto, es_pausa)."""
    lineas = []
    for cruda in ruta.read_text(encoding="utf-8").splitlines():
        m = LINEA_RE.match(cruda.strip())
        if not m:
            continue  # títulos, comentarios y líneas vacías no se leen
        hablante, texto = m.groups()
        pausa = MARCA_PAUSA in texto
        texto = texto.replace(MARCA_PAUSA, "").strip()
        if texto:
            lineas.append((VOCES[hablante], texto, pausa))
    return lineas


def ffmpeg(*args):
    subprocess.run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", *args], check=True)


async def sintetizar(voz, texto, destino: Path, sem: asyncio.Semaphore):
    """Genera un WAV mono de la línea, con caché y reintentos."""
    if destino.exists() and destino.stat().st_size > 0:
        return
    async with sem:
        for intento in range(1, REINTENTOS + 1):
            try:
                mp3 = destino.with_suffix(".mp3")
                await edge_tts.Communicate(texto, voz, proxy=PROXY).save(str(mp3))
                ffmpeg("-i", str(mp3), "-ar", str(SR), "-ac", "1", str(destino))
                mp3.unlink(missing_ok=True)
                return
            except Exception as e:  # red inestable: reintentar con espera creciente
                if intento == REINTENTOS:
                    raise RuntimeError(f"No se pudo generar: {texto[:60]}…") from e
                await asyncio.sleep(2 * intento)


def silencio(segundos: float, destino: Path):
    if not destino.exists():
        ffmpeg("-f", "lavfi", "-i", f"anullsrc=r={SR}:cl=mono", "-t", str(segundos), str(destino))


def duracion(ruta: Path) -> float:
    out = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(ruta)],
        capture_output=True, text=True, check=True,
    ).stdout.strip()
    return float(out)


async def generar_episodio(guion: Path):
    lineas = leer_guion(guion)
    if not lineas:
        print(f"  (sin líneas habladas) {guion.name}")
        return
    CACHE.mkdir(exist_ok=True)
    AUDIO.mkdir(exist_ok=True)

    sem = asyncio.Semaphore(PARALELO)
    segmentos = []
    tareas = []
    for voz, texto, pausa in lineas:
        clave = hashlib.sha1(f"{voz}|{texto}".encode("utf-8")).hexdigest()[:16]
        wav = CACHE / f"{clave}.wav"
        segmentos.append((wav, pausa))
        tareas.append(sintetizar(voz, texto, wav, sem))
    print(f"  Sintetizando {len(lineas)} líneas…")
    await asyncio.gather(*tareas)

    sil_corto = CACHE / f"silencio_{SILENCIO_LINEA}.wav"
    sil_largo = CACHE / f"silencio_{SILENCIO_PAUSA}.wav"
    silencio(SILENCIO_LINEA, sil_corto)
    silencio(SILENCIO_PAUSA, sil_largo)

    salida = AUDIO / f"{guion.stem}.mp3"
    with tempfile.TemporaryDirectory() as tmp:
        lista = Path(tmp) / "lista.txt"
        with lista.open("w", encoding="utf-8") as f:
            for i, (wav, pausa) in enumerate(segmentos):
                f.write(f"file '{wav.as_posix()}'\n")
                if i < len(segmentos) - 1 or pausa:
                    f.write(f"file '{(sil_largo if pausa else sil_corto).as_posix()}'\n")
        ffmpeg("-f", "concat", "-safe", "0", "-i", str(lista),
               "-ac", "1", "-ar", str(SR), "-c:a", "libmp3lame", "-b:a", "64k", str(salida))
    d = duracion(salida)
    print(f"  -> {salida.relative_to(BASE)}  ({int(d // 60)}:{int(d % 60):02d})")


def elegir_guiones(args):
    todos = sorted(GUIONES.glob("*.md"))
    if not args:
        return todos
    elegidos = []
    for a in args:
        p = Path(a)
        if p.suffix == ".md" and p.exists():
            elegidos.append(p.resolve())
        else:
            elegidos += [g for g in todos if g.name.startswith(a)]
    return elegidos


def main():
    if not shutil.which("ffmpeg") or not shutil.which("ffprobe"):
        sys.exit("Falta ffmpeg/ffprobe. Instálalo y vuelve a ejecutar (ver README).")
    guiones = elegir_guiones(sys.argv[1:])
    if not guiones:
        sys.exit("No encontré guiones para generar.")
    for g in guiones:
        print(f"Episodio: {g.name}")
        asyncio.run(generar_episodio(g))


if __name__ == "__main__":
    main()
