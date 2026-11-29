# Datos

Los datos crudos se mantienen localmente y no forman parte del repositorio público.

Estructura local sugerida:

```text
data/
├── physionet/
│   └── SC4001E0-PSG.edf
│
└── experimental/
    ├── biopac_equipoX.csv
    └── backyard_brains_equipoX.csv
```

## Registro PhysioNet utilizado

Los datos de referencia se obtienen de:

**Sleep-EDF Database Expanded v1.0.0** (o el dataset de PhysioNet utilizado en la Estación C)

https://physionet.org/content/sleep-edfx/1.0.0/

Para el análisis de referencia se utiliza un segmento del canal `Fpz-Cz` ($F_s = 100\text{ Hz}$).

El `.gitignore` evita que el contenido de `data/` sea incorporado accidentalmente al repositorio.

Los nombres anteriores son únicamente ejemplos. Use identificadores sin datos personales.