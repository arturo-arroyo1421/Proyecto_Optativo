# Instrumentación Biomédica — Práctica EMG

Repositorio de apoyo para la práctica de EMG de superficie de Instrumentación Biomédica.

## Objetivo general

Comparar dos sistemas de adquisición de EMG de superficie con un procedimiento común de
documentación y análisis:

1. **Vernier** — sistema comercial (sensor de Vernier + Logger Pro).
2. **Arduino** — sistema construido por el equipo (sensor EMG analógico + Arduino).

El objetivo no es decidir cuál sistema es "mejor", sino identificar qué diferencias pueden
explicarse por el sensor, el ancho de banda, la colocación de electrodos, la interferencia
y la cadena de adquisición.

## Flujo de trabajo

```text
mismo sujeto (S1) y mismo protocolo de contracciones
   ↓
Vernier ─────┐
             ├── mismo análisis ── comparación final
Arduino ─────┘
```

## Qué se documenta

Para cada sistema se registran, cuando estén disponibles:

- identificación del registro;
- sensor, músculo y colocación de electrodos;
- frecuencia de muestreo;
- unidades;
- filtros y configuración;
- inicio, fin y duración de cada contracción;
- RMS en contracción y en reposo, y relación señal/ruido (SNR);
- periodo entre contracciones;
- contenido en frecuencia (frecuencia mediana, interferencia de 60 Hz);
- estabilidad de línea basal, artefactos y ancho de banda.

## Estructura del repositorio

```text
2_Electromiografia_EMG/
├── README.md
├── requirements.txt
├── environment.yml
├── .gitignore
├── LICENSE
├── CITATION.cff
│
├── src/
│   ├── visualizar_csv.py
│   ├── marcar_contracciones.py
│   └── emg_grafica.py           (adquisición en vivo desde Arduino)
│
├── arduino/
│   └── EMGAn/EMGAn.ino          (programa de la placa)
│
├── notebooks/
│   ├── 01_vernier.ipynb
│   └── 02_arduino.ipynb
│
├── docs/
│   ├── PRACTICA_EMG.md
│   ├── ESTACION_A_VERNIER.md
│   ├── ESTACION_B_ARDUINO.md
│   └── GUIA_GIT.md
│
├── plantillas/
│   └── reporte_comparativo_emg.md
│
├── resultados/
│   ├── README.md
│   ├── equipoA_vernier.png
│   └── equipoA_arduino.png
│
└── data/
    ├── README.md
    └── experimental/    (copias anónimas; los originales se mantienen solo localmente)
```

Los registros experimentales se identifican únicamente con códigos anónimos
(`equipoA`, sujeto `S1`); no se publican nombres de voluntarios.

## Instalación

### Opción 1 — pip

```bash
pip install -r requirements.txt
```

### Opción 2 — Conda

```bash
conda env create -f environment.yml
conda activate emg-instrumentacion
```

## Instrucciones de la práctica

- [Descripción general de la práctica](docs/PRACTICA_EMG.md)
- [Estación A — Vernier](docs/ESTACION_A_VERNIER.md)
- [Estación B — Arduino](docs/ESTACION_B_ARDUINO.md)

Durante las dos estaciones deberán completar progresivamente:

- [Reporte comparativo EMG](plantillas/reporte_comparativo_emg.md)

Para documentar el avance mediante control de versiones consulten:

- [Guía de Git](docs/GUIA_GIT.md)

## Uso

### Adquisición con Arduino

1. Cargar `arduino/EMGAn/EMGAn.ino` en la placa.
2. Revisar `PUERTO` y `DURACION_S` en `src/emg_grafica.py` y cerrar el Monitor Serie.
3. Ejecutar:

```bash
python src/emg_grafica.py
```

Se guarda un archivo `emg_AAAAMMDD_HHMMSS.csv` con las columnas `t_s,adc`.

### Análisis

Coloquen los CSV (con nombres codificados) dentro de:

```text
data/experimental/
```

Para una vista rápida de cualquier CSV, revisen los parámetros de `src/visualizar_csv.py` y ejecuten:

```bash
python src/visualizar_csv.py
```

El análisis completo está en los notebooks (requieren `%matplotlib widget` para marcar con el mouse):

- `notebooks/01_vernier.ipynb`
- `notebooks/02_arduino.ipynb`

Registren los resultados en el [Reporte comparativo EMG](plantillas/reporte_comparativo_emg.md).

No modifiquen ni sobrescriban el archivo original exportado por el equipo. Conserven siempre
una copia del registro crudo y trabajen sobre una copia para el análisis.

El código de `src/` es una herramienta de visualización y medición asistida: la persona
decide dónde empieza y termina cada contracción; no hay detección automática.

## Datos fisiológicos

Se incluyen únicamente las **copias anónimas** de los registros de Vernier y Arduino
(`data/experimental/`, sujeto codificado `S1`), que contienen sólo tiempo y señal.
Los archivos originales exportados por cada equipo **no se incluyen**.

No deben publicarse nombres ni otros datos identificables de los voluntarios.
