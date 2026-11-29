# Datos

Los datos crudos se mantienen localmente y no forman parte del repositorio público.

Estructura local:

```text
data/
└── experimental/
    ├── vernier_equipoA_S1.csv              (columnas Tiempo_s, Potencial_mV, EKG_mV)
    ├── arduino_equipoA_S1_132348.csv       (sin señal)
    ├── arduino_equipoA_S1_132402.csv       (prueba)
    ├── arduino_equipoA_S1_132444.csv       (prueba)
    ├── arduino_equipoA_S1_132549.csv       (prueba)
    ├── arduino_equipoA_S1_132928.csv       (registro completo, el que se analiza)
    └── originales/                         (archivos tal como salieron de cada equipo)
        ├── vernier/   (.csv, .cmbl y captura de Logger Pro)
        └── arduino/   (emg_20260928_HHMMSS.csv)
```

Las copias de trabajo sólo cambian el nombre del archivo (y, en Vernier, los encabezados de
columna); los valores son idénticos a los originales.

El `.gitignore` evita que el contenido de `data/` sea incorporado accidentalmente al repositorio.
