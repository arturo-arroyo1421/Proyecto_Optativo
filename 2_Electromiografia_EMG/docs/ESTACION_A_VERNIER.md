# Estación A — Vernier

## Objetivo

Registrar EMG de superficie con un sistema comercial y documentar su configuración.

## Actividad

1. Preparar al voluntario y limpiar la piel en el sitio de los electrodos.
2. Colocar los electrodos sobre el músculo elegido (dos sobre el vientre muscular, en la
   dirección de las fibras, y la referencia sobre una zona eléctricamente inactiva, por
   ejemplo un hueso).
3. Registrar ~50 s con el protocolo de contracciones (ver `PRACTICA_EMG.md`).
4. Verificar visualmente que las contracciones se distingan del reposo.
5. Anotar, cuando el sistema lo permita:
   - sensor utilizado (¿es un sensor de EMG o de ECG?);
   - frecuencia de muestreo y duración;
   - filtros (del sensor y columnas calculadas por el software);
   - unidades o escala.
6. Exportar la señal a CSV y guardar también el archivo `.cmbl`.
7. Aplicar el procedimiento común con `notebooks/01_vernier.ipynb`.

## Notas de la sesión del 28/09/2026

- Se usó el **sensor EKG de Vernier** (auto-ID 15), no un sensor de EMG. Su ancho de banda
  está pensado para ECG y recorta buena parte del espectro de la EMG.
- Logger Pro agregó una columna calculada `EKG = Filtro paso bajo(Potencial, Tiempo, 0, 16)`.
  Para EMG se analiza la columna `Potencial`.

## Producto

Registro experimental + datos de configuración + columna Vernier del reporte comparativo.
