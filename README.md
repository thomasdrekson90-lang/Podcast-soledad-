# Podcast de estudio – Evaluación Psicológica (UCT 2026)

Serie de 9 episodios de estudio basados en los apuntes de la cátedra de Evaluación Psicológica (docente Claudia Escamilla, UCT 2026). Cada episodio es un diálogo entre **Sofía** (psicóloga clínica, explica) y **Tomás** (estudiante, pregunta y pide ejemplos), con mini-repaso a mitad, 4 preguntas tipo prueba con pausa de 5 segundos y cierre con los 5 conceptos clave.

**Escuchar en línea:** https://podcast-evaluacion-psicologica.netlify.app

Orden sugerido: de lo general a lo aplicado. Duración total: **2 h 24 min**.

## Episodios

| # | Episodio | Duración | PDF fuente |
|---|---|---|---|
| 01 | [Conceptos y modelos básicos](audio/01_conceptos_y_modelos.mp3) | 20:04 | 01_Conceptos_y_Modelos_Evaluacion_Psicologica.pdf |
| 02 | [El proceso de evaluación psicológica](audio/02_proceso_de_evaluacion.mp3) | 16:28 | 02_Proceso_Evaluacion_Psicologica.pdf |
| 03 | [La entrevista psicológica](audio/03_entrevista_psicologica.mp3) | 15:44 | 03_Entrevista_Psicologica_Pauta_y_Tecnicas.pdf |
| 04 | [La entrevista: garantías e hipótesis](audio/04_entrevista_garantias_e_hipotesis.mp3) | 15:22 | 04_Estrategias_Entrevista_Observacion_y_Autoinformes.pdf (Parte 1) |
| 05 | [La observación: fundamentos](audio/05_observacion_fundamentos.mp3) | 14:46 | 05_Observacion_Psicologica_Pauta_y_Ejemplos.pdf |
| 06 | [Observación sistemática y autoinformes](audio/06_observacion_sistematica_y_autoinformes.mp3) | 14:56 | 04_Estrategias_Entrevista_Observacion_y_Autoinformes.pdf (Parte 2) |
| 07 | [Del motivo de consulta a las hipótesis](audio/07_motivo_consulta_e_hipotesis.mp3) | 15:20 | 06_Motivo_Consulta_Hipotesis_Proyectivas_y_Cuestionarios.pdf (Parte 1) |
| 08 | [Técnicas proyectivas y cuestionarios](audio/08_proyectivas_y_cuestionarios.mp3) | 15:50 | 06_Motivo_Consulta_Hipotesis_Proyectivas_y_Cuestionarios.pdf (Parte 2) |
| 09 | [El informe psicológico](audio/09_informe_psicologico.mp3) | 15:43 | 07_Informe_Psicologico.pdf |

### Descripción de cada episodio

**01 – Conceptos y modelos básicos.**
Qué es la evaluación psicológica y en qué se diferencia del psicodiagnóstico, el testing y la valoración; historia (Galton, Cattell, Binet y diez hitos).
Los seis modelos teóricos comparados con los ejes de Coan, los cuatro niveles de inferencia, las polémicas y el marco integrador de Staats.

**02 – El proceso de evaluación psicológica.**
Las cuatro fases del enfoque descriptivo-predictivo aplicadas al caso JM: recogida de información, hipótesis, contrastación e informe.
El enfoque interventivo-valorativo (siete fases), cuándo se indica cada uno y la metáfora del embudo para ordenar las técnicas.

**03 – La entrevista psicológica.**
Definición, tipos según estructura, actitudes del entrevistador y las diez técnicas verbales (paráfrasis, reflejo, clarificación, etc.).
Fases inicial, intermedia y final, ámbitos de salud, laboral y educativo, y la pauta de aplicación en seis pasos.

**04 – La entrevista: garantías e hipótesis.**
La entrevista como estrategia de evaluación: usos, problemas del autoinforme, componentes y primera entrevista en contextos clínico, forense y laboral.
Su uso para comprobar hipótesis (cuantificación, semejanza, ajuste al criterio) y las garantías de fiabilidad, validez y precisión.

**05 – La observación: fundamentos.**
Definición de observación científica, sus cinco pares de modalidades, el proceso en cinco pasos y los instrumentos de registro.
Fuentes de error (efecto halo, indulgencia, tendencia central), muestreo, unidades de medida y ejemplos clínicos y hospitalarios.

**06 – Observación sistemática y autoinformes.**
Qué observar, qué medir, con qué registrar y cuándo observar: unidades de análisis, matrices, mapas de conducta y tipos de muestreo.
Los autoinformes: precisión según temporalidad, accesibilidad y contrastabilidad, autoinformes directos e indirectos y tipos de preguntas y respuestas.

**07 – Del motivo de consulta a las hipótesis.**
Motivo manifiesto, demanda, problema psicológico y derivación; las doce preguntas orientadoras y cómo construir clínicamente el motivo de consulta.
Los siete tipos de hipótesis, la fórmula para formularlas, el paso a la pregunta de evaluación y los ocho criterios para elegir instrumentos.

**08 – Técnicas proyectivas y cuestionarios.**
Rorschach, TAT, CAT y técnicas gráficas (persona bajo la lluvia, HTP, figura humana, familia) y cómo interpretar indicadores sin sobreinterpretar.
Cuestionarios STAI, BDI-II, PHQ-9 y GAD-7: estructura, puntuación y por qué un puntaje no equivale a un diagnóstico (caso Valentina).

**09 – El informe psicológico.**
Funciones y características de un buen informe y sus diez partes, de la identificación a la firma, con ejemplos de redacción.
Distinción entre observación e interpretación, criterios éticos, lenguaje adecuado e inadecuado y el caso Camila.

## Estructura del repositorio

- `*.pdf` – apuntes originales, renombrados por tema.
- `guiones/` – guion de cada episodio en Markdown. Cada línea hablada empieza con `SOFIA:` o `TOMAS:`; `[PAUSA]` marca 5 s de silencio.
- `audio/` – episodios en MP3.
- `generar_audio.py` – genera los MP3 a partir de los guiones.
- `reproductor.html` – reproductor web: lista de episodios, onda con las 4 preguntas marcadas, tarjeta de pregunta durante la pausa, velocidad, ±15 s y avance guardado. Incluye una sección “Practicar” con 12 preguntas de alternativas por episodio (108 en total), con corrección y explicación inmediatas, repaso de las falladas y un repaso general de 20 preguntas al azar. Ábrelo en el navegador junto a la carpeta `audio/`.
- `Guia_de_contenidos_podcast.pdf` – guía con los contenidos, preguntas y conceptos clave de cada episodio.

## Volver a generar el audio

Requisitos: Python 3, `pip install edge-tts` y `ffmpeg`.

- Windows: `winget install Gyan.FFmpeg`
- macOS: `brew install ffmpeg`
- Linux (Ubuntu/Debian): `sudo apt install ffmpeg`

```bash
python generar_audio.py        # todos los episodios
python generar_audio.py 03     # solo el episodio 03
```

Voces: Sofía = `es-CL-CatalinaNeural`, Tomás = `es-CL-LorenzoNeural`. Se insertan 0,4 s de silencio entre líneas y 5 s después de cada pregunta tipo prueba.
