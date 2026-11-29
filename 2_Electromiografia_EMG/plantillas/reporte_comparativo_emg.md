# Reporte comparativo EMG

## Equipo

- Equipo: equipoA (integrantes registrados en el repositorio)
- Fecha: sesión de adquisición 28/09/2026
- Commit final: el hash se entrega en Classroom (un commit no puede contener su propio hash)

## 1. Configuración

| Parámetro | Vernier | Arduino |
|---|---|---|
| Registro / sujeto codificado | S1 — `vernier_equipoA_S1.csv` (Logger Pro 3.16.2, interfaz LabQuest) | S1 — `arduino_equipoA_S1_132928.csv` (único registro completo de los 5 de la sesión) |
| Sensor | Sensor **EKG** de Vernier (auto-ID 15), usado para EMG | Sensor EMG analógico (modelo no registrado) → A0 de Arduino |
| Músculo / colocación de electrodos | No registrado | No registrado |
| Frecuencia de muestreo | 1000 Hz | 1000 Hz (2 muestras perdidas en 50 s) |
| Unidades | mV (calibración de fábrica; paso de cuantización ≈ 1.2 µV, medido) | Cuentas del ADC de 10 bits (1 cuenta ≈ 4.89 mV a la entrada del ADC; ganancia del sensor desconocida) |
| Filtros conocidos | Ancho de banda del sensor de ECG (medido: < 1 % de la potencia arriba de 100 Hz). La columna `EKG` es un pasa-bajas digital de 16 Hz de Logger Pro (no se usó) | Ninguno digital. Filtros del sensor no documentados |
| Duración analizada | 50 s (registro completo) | 50 s (registro completo) |
| Segmento de reposo de referencia | 16.5–19.5 s | 16.5–19.5 s |

## 2. Contracciones

### Vernier (señal `Potencial`, mV)

| # | Inicio (s) | Fin (s) | Duración (s) | RMS (mV) | SNR (dB) |
|---|---:|---:|---:|---:|---:|
| 1 | 0.67 | 1.12 | 0.45 | 0.081 | 13.1 |
| 2 | 1.64 | 1.98 | 0.34 | 0.107 | 15.5 |
| 3 | 2.71 | 3.16 | 0.45 | 0.098 | 14.7 |
| 4 | 3.77 | 4.26 | 0.49 | 0.140 | 17.9 |
| 5 | 4.86 | 5.25 | 0.39 | 0.118 | 16.3 |
| 6 | 5.84 | 6.22 | 0.38 | 0.072 | 12.1 |
| 7 | 6.80 | 7.21 | 0.41 | 0.106 | 15.4 |
| 8 | 7.85 | 8.25 | 0.40 | 0.123 | 16.7 |
| 9 | 8.90 | 9.40 | 0.50 | 0.117 | 16.3 |
| 10 | 10.22 | 10.68 | 0.46 | 0.082 | 13.2 |
| 11 | 11.51 | 11.87 | 0.36 | 0.091 | 14.1 |
| 12 | 12.61 | 13.09 | 0.48 | 0.082 | 13.2 |
| 13 | 13.91 | 14.62 | 0.71 | 0.073 | 12.3 |
| Sostenida | 20.15 | 38.79 | 18.64 | 0.126 | 16.9 |
| Final 1 | 41.51 | 44.71 | 3.20 | 0.126 | 16.9 |
| Final 2 | 45.56 | 47.19 | 1.63 | 0.104 | 15.2 |

### Arduino (señal cruda del ADC, cuentas)

| # | Inicio (s) | Fin (s) | Duración (s) | RMS (cuentas) | SNR (dB) | SNR sin armónicos de 60 Hz (dB) |
|---|---:|---:|---:|---:|---:|---:|
| 1 | 0.56 | 0.89 | 0.33 | 82.2 | 3.1 | 27.0 |
| 2 | 1.35 | 1.89 | 0.54 | 75.5 | 2.4 | 24.3 |
| 3 | 2.54 | 2.86 | 0.32 | 73.7 | 2.2 | 23.7 |
| 4 | 3.51 | 3.83 | 0.32 | 81.0 | 3.0 | 26.0 |
| 5 | 4.50 | 4.87 | 0.37 | 90.7 | 4.0 | 28.1 |
| 6 | 5.62 | 5.87 | 0.25 | 113.6 | 5.9 | 30.1 |
| 7 | 6.76 | 7.07 | 0.31 | 79.3 | 2.8 | 24.6 |
| 8 | 7.81 | 8.22 | 0.41 | 77.5 | 2.6 | 25.4 |
| 9 | 8.91 | 9.26 | 0.35 | 74.9 | 2.3 | 25.0 |
| 10 | 9.80 | 10.29 | 0.49 | 76.8 | 2.5 | 26.0 |
| 11 | 10.89 | 11.33 | 0.44 | 64.1 | 0.9 | 24.1 |
| 12 | 11.99 | 12.47 | 0.48 | 75.0 | 2.3 | 25.0 |
| 13 | 13.31 | 13.71 | 0.40 | 105.0 | 5.2 | 29.3 |
| 14 | 14.33 | 14.77 | 0.44 | 72.5 | 2.0 | 24.2 |
| 15 | 15.49 | 15.66 | 0.17 | 81.7 | 3.1 | 25.6 |
| Sostenida | 20.20 | 40.30 | 20.10 | 67.6 | 1.4 | 20.9 |

## 3. Resultados

| Parámetro | Vernier | Arduino |
|---|---:|---:|
| Contracciones breves marcadas | 13 | 15 |
| Duración de las breves (s) | 0.45 (DE 0.09) | 0.37 (DE 0.10) |
| Periodo entre contracciones breves (s) | 1.10 (DE 0.13) → 54 por minuto | 1.07 (DE 0.13) → 56 por minuto |
| Duración de la sostenida (s) | 18.6 | 20.1 |
| RMS en reposo | 0.018 mV | 57.5 cuentas (≈ 0.28 V en el ADC) |
| RMS de las breves | 0.099 mV (DE 0.021) | 81.6 cuentas (DE 12.8) |
| RMS de la sostenida | 0.126 mV | 67.6 cuentas |
| SNR de las breves (dB) | 14.7 (DE 1.8) | 2.9 (DE 1.3); 25.9 sin armónicos de 60 Hz |
| SNR de la sostenida (dB) | 16.9 | 1.4; 20.9 sin armónicos de 60 Hz |
| Potencia del reposo en 60 Hz y armónicos | 0.7 % | 99.7 % (pico principal en 120 Hz) |
| Frecuencia mediana en la sostenida (10–500 Hz) | 12.7 Hz | 100.6 Hz (sin armónicos de 60 Hz) |
| Frecuencia mediana, primeros / últimos 5 s | 11.7 / 19.5 Hz (no interpretable) | 98.6 / 106.4 Hz |
| Estabilidad de línea basal (1–3) | 3 | 2 |
| Distinción contracción / reposo (1–3) | 3 | 2 |
| Interferencia de red (1–3) | 3 | 1 |
| Artefactos de movimiento (1–3) | 3 | 2 |
| Ancho de banda para EMG (1–3) | 1 | 3 |

Criterios utilizados:

- Las contracciones se marcaron manualmente sobre la gráfica (inicio y fin) con ayuda de la
  envolvente RMS de 100 ms (`notebooks/`); las marcas quedan guardadas en `INTERVALOS_GUARDADOS`.
- Línea basal: media del segmento de reposo. RMS calculado sobre la señal menos esa media.
- $SNR = 20\log_{10}(RMS_{contracción}/RMS_{reposo})$.
- "Sin armónicos de 60 Hz": diagnóstico con filtros *notch* (Q = 30) en 60, 120, …, 480 Hz,
  sólo para cuantificar la interferencia. No forma parte del procedimiento común.
- Espectros con el método de Welch (segmentos de 1024 muestras). Frecuencia mediana entre 10 y 500 Hz.
- Calidad: 1 = deficiente, 2 = aceptable, 3 = buena (un valor más alto siempre indica mejor calidad).
- Las amplitudes (RMS) **no son comparables entre sistemas**: están en unidades distintas y la
  ganancia del sensor de Arduino no se conoce. Sí son comparables las duraciones, el periodo,
  la SNR y el contenido en frecuencia.

## 4. Discusión

1. ¿En cuál registro fue más sencillo identificar las contracciones? ¿Por qué?
2. ¿Por qué no pueden compararse directamente las amplitudes de ambos sistemas? ¿Qué dato
   haría falta para expresar la señal de Arduino en mV en la piel?
3. Vernier tiene mejor SNR pero una frecuencia mediana de ~12 Hz; Arduino tiene la frecuencia
   mediana esperada (~100 Hz) pero casi toda su potencia en reposo es interferencia. ¿Qué
   elemento de cada cadena de adquisición explica cada resultado?
4. ¿Por qué la interferencia aparece en 120 Hz y no en 60 Hz? ¿Qué etapa podría producir
   esa duplicación de frecuencia?
5. ¿Qué diferencias pueden explicarse por la colocación de los electrodos y cuáles por el
   sensor y la cadena de adquisición?
6. Antes de aplicar filtrado digital, ¿qué problema intentaría corregir primero en la
   adquisición con Arduino? (por ejemplo: referencia/tierra del sensor, longitud y trenzado de
   cables, alimentación de la laptop desde la red, contacto de los electrodos).
7. ¿Se puede evaluar fatiga muscular con alguno de los dos registros? Justifique.

## 5. Figuras

- `resultados/equipoA_vernier.png`
- `resultados/equipoA_arduino.png`

## 6. Conclusión instrumental

Explique brevemente qué aprendió el equipo sobre adquisición, documentación, calidad y
comparación de señales EMG.
