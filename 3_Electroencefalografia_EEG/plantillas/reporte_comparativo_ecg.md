# Reporte comparativo EEG

## Equipo

- Integrantes: Canela-Lupercio P., Cerros-Tlaxca J., Guzmán-Morales A.
- Fecha:
- Commit final:

## 1. Configuración

| Parámetro | PhysioNet | BIOPAC | Backyard Brains |
|---|---|---|---|
| Registro / sujeto codificado | | | |
| Montaje / derivación (10-20) | | | |
| Frecuencia de muestreo (Hz) | | | |
| Unidades | | | |
| Filtros conocidos | | | |
| Duración analizada (s) | | | |

## 2. Análisis espectral por bandas (Actividad espontánea)

### PhysioNet

| Banda | Rango (Hz) | Frecuencia dominante (Hz) | Potencia relativa (%) |
|---|---:|---:|---:|
| Delta | 0.5 – 4 | | |
| Theta | 4 – 8 | | |
| Alfa | 8 – 13 | | |
| Beta | 13 – 30 | | |

### BIOPAC (Ojos abiertos vs. Ojos cerrados)

| Banda | Rango (Hz) | Potencia Ojos Abiertos (%) | Potencia Ojos Cerrados (%) |
|---|---:|---:|---:|
| Delta | 0.5 – 4 | | |
| Theta | 4 – 8 | | |
| Alfa | 8 – 13 | | |
| Beta | 13 – 30 | | |

## 3. Respuestas evocadas (Backyard Brains)

| Parámetro | Valor medido |
|---|---|
| Tipo de estímulo (visual / auditivo) | |
| Número de ensayos promediados ($N$) | |
| Latencia del pico principal (ms) | |
| Amplitud pico a pico ($\mu\text{V}$) | |
| Mejora cualitativa de SNR tras promediado | |

## 4. Evaluación comparativa de calidad de señal

| Parámetro | PhysioNet | BIOPAC | Backyard Brains |
|---|---:|---:|---:|
| Amplitud pico a pico típica ($\mu\text{V}$) | | | |
| Estabilidad de línea basal (1–3) | | | |
| Claridad del ritmo Alfa / componente evocado (1–3) | | | |
| Ruido de red ($60\text{ Hz}$) y alta frecuencia (1–3) | | | |
| Artefactos oculares (EOG) / musculares (EMG) (1–3) | | | |

## 5. Discusión

1. ¿En cuál registro fue más evidente la modulación del ritmo Alfa ($8\text{--}13\text{ Hz}$)? ¿Por qué?
2. ¿Cómo influye el promediado coherente en la detección de respuestas evocadas frente a la actividad EEG espontánea?
3. ¿Son directamente comparables las amplitudes absolutas entre PhysioNet, BIOPAC y Backyard Brains? Justifique.
4. ¿Qué diferencias pueden explicarse por el montaje de electrodos (Sistema 10-20) y la impedancia piel-electrodo?
5. ¿Qué diferencias pueden atribuirse a la cadena de adquisición y al ancho de banda de los filtros?
6. Antes de aplicar filtrado digital, ¿qué problema de adquisición (artefacto o ruido) intentaría corregir primero en el montaje experimental?

## 6. Figuras

Inserte una figura representativa de cada fuente (`resultados/`), sin datos identificables.

## 7. Conclusión instrumental

Explique brevemente qué aprendió el equipo sobre adquisición, impedancia, filtrado, análisis espectral y promediado coherente de señales EEG.