# Práctica EEG — BIOPAC, Backyard Brains y PhysioNet

## Propósito

Aplicar un mismo procedimiento de documentación y análisis a tres fuentes de señal EEG.

## Estaciones

- **A — BIOPAC:** registro y análisis de actividad cortical espontánea (ritmo alfa).
- **B — Backyard Brains:** registro y promediado de respuestas evocadas.
- **C — PhysioNet:** aprendizaje inicial del procedimiento de análisis espectral sobre un registro de referencia.

## Procedimiento común

Para cada fuente:

1. Documentar el origen del registro (código anónimo).
2. Anotar el montaje o derivación (Sistema Internacional 10-20).
3. Anotar frecuencia de muestreo ($F_s$) y unidades ($\mu\text{V}$).
4. Seleccionar un segmento representativo con calidad aceptable (sin saturación ni movimiento severo).
5. Aplicar el filtrado digital correspondiente (pasabanda $0.5\text{--}45\text{ Hz}$ y filtro Notch de $60\text{ Hz}$ si aplica).
6. Calcular el espectro de potencia (FFT / Densidad Espectral de Potencia) y determinar las bandas:
   - **Delta:** $0.5\text{--}4\text{ Hz}$
   - **Theta:** $4\text{--}8\text{ Hz}$
   - **Alfa:** $8\text{--}13\text{ Hz}$
   - **Beta:** $13\text{--}30\text{ Hz}$
7. En respuestas evocadas, medir la latencia ($\text{ms}$) y amplitud pico a pico ($\mu\text{V}$) tras el promediado coherente.
8. Evaluar estabilidad de línea basal, ruido de alta frecuencia y artefactos (parpadeo/EOG, tensión muscular/EMG).
9. Comparar los tres registros justificando las diferencias desde el punto de vista instrumental y fisiológico.

## Importante

PhysioNet corresponde a otro sujeto y protocolo de registro. Por tanto, no se espera que las amplitudes o potencias absolutas coincidan con BIOPAC y Backyard Brains.

Una diferencia entre dos registros no significa automáticamente que uno esté mal. Debe revisarse qué cambió: estado fisiológico del sujeto (ojos abiertos vs. cerrados, vigilia vs. sueño, estímulo), montaje de electrodos, impedancia de contacto, filtros, ganancia o cadena de adquisición.