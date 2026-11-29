# Instrumentación Biomédica — Práctica EEG

Repositorio de apoyo para la práctica de Electroencefalografía (EEG) del Módulo 3 de Instrumentación Biomédica.

## Objetivo general

Comparar tres fuentes de señal EEG utilizando un procedimiento común de documentación y análisis:

1. **BIOPAC** — registro y análisis de actividad cortical espontánea (ritmo alfa).
2. **Backyard Brains** — registro y promediado de respuestas evocadas.
3. **PhysioNet** — registro de referencia para validar el procedimiento de análisis espectral.

El objetivo no es decidir cuál sistema es "mejor", sino identificar qué diferencias pueden explicarse por el estado fisiológico del sujeto, el montaje de electrodos (Sistema 10-20), el ancho de banda de los filtros y la cadena de adquisición.

## Flujo de trabajo

```text
PhysioNet
   ↓
aprender el procedimiento común (filtrado y PSD)
   ↓
BIOPAC ──────────┐
                 ├── mismo análisis ── comparación final
Backyard Brains ─┘
```

## Qué se documenta

Para cada fuente se registran, cuando estén disponibles:

- identificación del registro (código anónimo);
- montaje o derivación (ej. bipolar occipital/frontal);
- frecuencia de muestreo ($F_s$);
- unidades ($\mu\text{V}$);
- filtros aplicados (pasa-altas, pasa-bajas y filtro rechaza-banda / Notch de $60\text{ Hz}$);
- duración del segmento analizado;
- potencia relativa y frecuencia dominante por bandas (Delta: $0.5\text{--}4\text{ Hz}$, Theta: $4\text{--}8\text{ Hz}$, Alfa: $8\text{--}13\text{ Hz}$, Beta: $13\text{--}30\text{ Hz}$);
- latencia y amplitud pico a pico en respuestas evocadas;
- estabilidad de línea basal, ruido y artefactos (parpadeo/EOG, movimiento, EMG).

## Estructura del repositorio

```text
3_Electroencefalografia_EEG/
├── README.md
├── requirements.txt
├── environment.yml
├── .gitignore
├── LICENSE
├── CITATION.cff
│
├── src/
│   ├── visualizar_physionet.py
│   └── visualizar_csv.py
│
├── notebooks/
│   ├── 01_physionet.ipynb
│   ├── 02_biopac.ipynb
│   └── 03_backyard_brains.ipynb
│
├── docs/
│   ├── PRACTICA_EEG.md
│   ├── ESTACION_A_BIOPAC.md
│   ├── ESTACION_B_BACKYARD_BRAINS.md
│   └── ESTACION_C_PHYSIONET.md
│
├── plantillas/
│   └── reporte_comparativo_eeg.md
│
├── resultados/
│   ├── README.md
│   ├── equipoX_physionet.png
│   ├── equipoX_biopac.png
│   └── equipoX_backyard_brains.png
│
└── data/
    └── README.md        (los registros crudos se mantienen solo localmente)
```

Los registros experimentales se identifican únicamente con códigos anónimos (`equipoX`, sujeto `S1`); no se publican nombres ni datos identificables de voluntarios.

## Instalación

### Opción 1 — pip

```bash
pip install -r requirements.txt
```

### Opción 2 — Conda

```bash
conda env create -f environment.yml
conda activate eeg-instrumentacion
```

## Instrucciones de la práctica

La práctica está organizada en tres estaciones:

- [Descripción general de la práctica](docs/PRACTICA_EEG.md)
- [Estación A — BIOPAC](docs/ESTACION_A_BIOPAC.md)
- [Estación B — Backyard Brains](docs/ESTACION_B_BACKYARD_BRAINS.md)
- [Estación C — PhysioNet](docs/ESTACION_C_PHYSIONET.md)

Durante las tres estaciones deberán completar progresivamente:

- [Reporte comparativo EEG](plantillas/reporte_comparativo_eeg.md)

## Datos fisiológicos

Los archivos crudos de BIOPAC, Backyard Brains y PhysioNet **no se incluyen en este repositorio público**.

No deben publicarse nombres ni otros datos identificables de los participantes.

## Control de versiones

Git permite conservar cómo evoluciona el trabajo experimental. Un historial recomendado es:

```text
Completa comparación BIOPAC, Backyard Brains y PhysioNet
Agrega análisis de respuestas evocadas con Backyard Brains
Agrega mediciones y espectro alfa del registro BIOPAC
Agrega análisis espectral del EEG de referencia PhysioNet
```