# Datos

Las **copias anónimas** de trabajo de BIOPAC y Vernier (sujeto codificado `S1`) sí se
incluyen en el repositorio para que puedan revisarse y reproducirse los notebooks. Sólo
contienen tiempo y señal; no hay nombres ni otros datos de los voluntarios. Los
**originales** de cada equipo y el registro de PhysioNet se mantienen localmente.

Estructura:

```text
data/
├── physionet/
│   ├── 16265.hea
│   └── 16265.dat
│
└── experimental/
    ├── biopac_equipoA_S1.csv        (se sube)
    ├── vernier_equipoA_S1_DII.csv   (se sube)
    └── originales/                  (sólo local)
```

## Registro PhysioNet utilizado

Los datos de referencia se obtienen de:

**MIT-BIH Normal Sinus Rhythm Database v1.0.0**

https://physionet.org/content/nsrdb/1.0.0/

Para el ejemplo de esta práctica se utiliza el registro `16265`.

Descargue:

```text
16265.hea
16265.dat
```

El `.gitignore` sólo deja pasar las dos copias anónimas; cualquier otro archivo dentro de
`data/` (incluidos `originales/` y `physionet/`) queda fuera. El registro de PhysioNet se
descarga del enlace anterior.

Los nombres anteriores son únicamente ejemplos. Use identificadores sin datos personales.
