# Datos

Las **copias anónimas** de trabajo (sujeto codificado `S1`) sí se incluyen en el repositorio
para que puedan revisarse y reproducirse los notebooks. Sólo contienen tiempo y señal; no hay
nombres ni otros datos del voluntario. Los **originales** de cada equipo se mantienen
localmente y no se suben.

Estructura:

```text
data/
└── experimental/
    ├── vernier_equipoA_S1.csv              (columnas Tiempo_s, Potencial_mV, EKG_mV)
    ├── arduino_equipoA_S1_132348.csv       (sin señal)
    ├── arduino_equipoA_S1_132402.csv       (prueba)
    ├── arduino_equipoA_S1_132444.csv       (prueba)
    ├── arduino_equipoA_S1_132549.csv       (prueba)
    ├── arduino_equipoA_S1_132928.csv       (registro completo, el que se analiza)
    └── originales/                         (sólo local: archivos tal como salieron de cada equipo)
        ├── vernier/   (.csv, .cmbl y captura de Logger Pro)
        └── arduino/   (emg_20260928_HHMMSS.csv)
```

Las copias de trabajo sólo cambian el nombre del archivo (y, en Vernier, los encabezados de
columna); los valores son idénticos a los originales.

El `.gitignore` sólo deja pasar `vernier_equipoA_S1.csv` y `arduino_equipoA_S1_*.csv`;
cualquier otro archivo dentro de `data/` (incluido `originales/`) queda fuera.
