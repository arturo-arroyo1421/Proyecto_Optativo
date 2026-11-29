# Reporte comparativo ECG

## Equipo

- Equipo: equipoA (integrantes registrados en el repositorio)
- Fecha: sesión de adquisición 17/09/2026
- Commit final: el hash se entrega en Classroom (un commit no puede contener su propio hash)

## 1. Configuración

| Parámetro | PhysioNet | BIOPAC | Vernier |
|---|---|---|---|
| Registro / sujeto codificado | NSRDB 16265 (sujeto anónimo de la base) | S1 — BIOPAC MP150 + ECG100C, AcqKnowledge | S1 — sensor EKG Vernier, Logger Pro 3.16.2 (interfaz no registrada) |
| Montaje / derivación | Canal ECG1 (derivación no especificada por la base) | DII medida directamente (canal Lead II). Electrodos de extremidades según [video de referencia](https://youtu.be/Kbjta1OGcZw); ubicación exacta no registrada | DII (registro D2): triángulo de Einthoven según la configuración de Vernier; + pierna izquierda, − brazo derecho, tercer electrodo como referencia; ubicación exacta no registrada |
| Frecuencia de muestreo | 128 Hz | 500 Hz | 200 Hz |
| Unidades | mV (ADC de 12 bits, 200 unidades/mV → 5 µV por unidad) | mV (16 bits; rango ±5 mV con ganancia 2000 → 0.15 µV por unidad) | mV (calibración de fábrica del sensor; paso de cuantización ≈1.2 µV, medido) |
| Filtros conocidos | No especificados por la base | Pasa-altas 0.05 Hz (inferido); pasa-bajas 35 Hz desactivado → 150 Hz según especificaciones del ECG100C; sin filtrado digital | Pasa-bajas digital de Logger Pro, fc = 16 Hz (columna calculada `lowPassFilter("Potencial", "Tiempo", 0, 16)`; −3 dB medido entre 14 y 20 Hz; retardo 15 ms). Filtros analógicos del sensor no documentados |
| Duración analizada | 10 s (0–10 s del registro) | 10 s (0–10 s de 40 s registrados) | 5 s (registro completo: Logger Pro estaba configurado con duración máxima de 5 s) |

## 2. Intervalos R–R

### PhysioNet

| Intervalo | RR (s) | FC (lpm) |
|---|---:|---:|
| 1 | 0.602 | 99.7 |
| 2 | 0.609 | 98.5 |
| 3 | 0.602 | 99.7 |
| 4 | 0.617 | 97.2 |
| 5 | 0.617 | 97.2 |
| 6 | 0.617 | 97.2 |
| 7 | 0.602 | 99.7 |
| 8 | 0.602 | 99.7 |
| 9 | 0.617 | 97.2 |
| 10 | 0.617 | 97.2 |
| 11 | 0.641 | 93.7 |
| 12 | 0.633 | 94.8 |
| 13 | 0.617 | 97.2 |
| 14 | 0.625 | 96.0 |
| 15 | 0.641 | 93.7 |

### BIOPAC

| Intervalo | RR (s) | FC (lpm) |
|---|---:|---:|
| 1 | 0.826 | 72.6 |
| 2 | 0.804 | 74.6 |
| 3 | 0.750 | 80.0 |
| 4 | 0.696 | 86.2 |
| 5 | 0.662 | 90.6 |
| 6 | 0.704 | 85.2 |
| 7 | 0.784 | 76.5 |
| 8 | 0.766 | 78.3 |
| 9 | 0.836 | 71.8 |
| 10 | 0.876 | 68.5 |
| 11 | 0.828 | 72.5 |
| 12 | 0.766 | 78.3 |

### Vernier

| Intervalo | RR (s) | FC (lpm) |
|---|---:|---:|
| 1 | 0.750 | 80.0 |
| 2 | 0.755 | 79.5 |
| 3 | 0.710 | 84.5 |
| 4 | 0.720 | 83.3 |
| 5 | 0.750 | 80.0 |
| 6 | 0.780 | 76.9 |

## 3. Resultados

| Parámetro | PhysioNet | BIOPAC | Vernier |
|---|---:|---:|---:|
| RR promedio (s) | 0.617 (DE 0.013) | 0.775 (DE 0.064) | 0.744 (DE 0.025) |
| FC promedio (lpm) | 97.3 (DE 2.1) | 77.9 (DE 6.6) | 80.7 (DE 2.8) |
| Amplitud de R | 2.93 mV (DE 0.09) | 0.73 mV (DE 0.13) | 0.39 mV (DE 0.06) en la señal filtrada; 0.57 mV en la cruda |
| Estabilidad de línea basal (1–3) | 3 | 3 | 2 |
| Claridad QRS (1–3) | 3 | 3 | 2 |
| Ruido de alta frecuencia (1–3) | 2 | 2 | 3 |
| Artefactos de movimiento (1–3) | 3 | 3 | 3 |

Criterios utilizados:

- RR y FC: promedio de los intervalos marcados (DE = desviación estándar); $FC_i = 60/RR_i$.
- Amplitud de R: pico R menos la línea basal, estimada como la mediana del segmento analizado; se reporta el promedio de todos los R marcados.
- Calidad: 1 = deficiente, 2 = aceptable, 3 = buena (un valor más alto siempre indica mejor calidad; por ejemplo, ruido = 3 significa poco ruido).
- Vernier: se analizó la columna `EKG` (filtrada por Logger Pro), que es la que muestra el software; la calidad se califica sobre esa señal.
- Los picos R se marcaron manualmente sobre la gráfica (`notebooks/`); el clic se ajusta a la muestra máxima dentro de ±40 ms.

## 4. Discusión

1. ¿En cuál registro fue más sencillo identificar los QRS? ¿Por qué?
2. ¿Son directamente comparables las frecuencias cardíacas de PhysioNet y los voluntarios? Justifique.
3. ¿Son directamente comparables las amplitudes de R? Justifique.
4. ¿Qué diferencias pueden explicarse por la derivación o colocación de electrodos?
5. ¿Qué diferencias pueden atribuirse a la cadena de adquisición?
6. Antes de aplicar filtrado digital, ¿qué problema intentaría corregir primero en la adquisición?

## 5. Figuras

Inserte una figura representativa de cada fuente, sin datos identificables.

## 6. Conclusión instrumental

Explique brevemente qué aprendió el equipo sobre adquisición, documentación, calidad y comparación de señales ECG.
