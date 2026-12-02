# Práctica EEG — BIOPAC, Backyard Brains y PhysioNet

## Propósito

Aplicar un mismo procedimiento de documentación y análisis a tres fuentes de señal EEG.

## Estaciones

- **A — BIOPAC:** registro y análisis de actividad.
- **B — Backyard Brains:** registro y promediado de respuestas evocadas.
- **C — PhysioNet:** aprendizaje inicial del procedimiento de análisis espectral sobre un registro de referencia.

## Procedimiento común

Para cada fuente:

1. Documentar el origen del registro.
2. Anotar el montaje o derivación.
3. Anotar frecuencia de muestreo y unidades.
4. Seleccionar un segmento representativo con calidad aceptable.
5. Aplicar el filtrado digital correspondiente.
6. Calcular el espectro de potencia.
7. En respuestas evocadas, medir la latencia y amplitud pico a pico tras el promediado coherente.
8. Evaluar estabilidad de línea basal, ruido de alta frecuencia y artefactos.
9. Comparar los tres registros justificando las diferencias desde el punto de vista instrumental y fisiológico.

## Importante

PhysioNet corresponde a otro sujeto y protocolo de registro. Por tanto, no se espera que las amplitudes o potencias absolutas coincidan con BIOPAC y Backyard Brains.

Una diferencia entre dos registros no significa automáticamente que uno esté mal. Debe revisarse qué cambió: estado fisiológico del sujeto, montaje de electrodos, impedancia de contacto, filtros, ganancia o cadena de adquisición.