# Práctica EMG — Vernier y Arduino

## Propósito

Aplicar un mismo procedimiento de documentación y análisis a dos sistemas que registran
EMG de superficie del mismo sujeto y con el mismo protocolo de contracciones.

## Estaciones

- **A — Vernier:** adquisición con un sistema comercial (sensor de Vernier + Logger Pro).
- **B — Arduino:** adquisición con un sistema construido por el equipo (sensor EMG analógico + Arduino).

## Protocolo de contracciones

El mismo en ambos sistemas (~50 s):

1. Contracciones breves repetidas, aproximadamente una por segundo (0–15 s).
2. Reposo (~15–20 s).
3. Contracción sostenida (~20–40 s).
4. Reposo hasta el final del registro (en Vernier hubo además dos contracciones al final).

## Procedimiento común

Para cada sistema:

1. Documentar el origen del registro (sensor, interfaz, software, archivo).
2. Anotar el músculo y la colocación de los electrodos (activo, referencia, tierra).
3. Anotar frecuencia de muestreo, unidades y filtros conocidos.
4. Elegir un segmento de **reposo** de al menos 3 s como referencia de ruido.
5. Marcar el **inicio** y el **fin** de cada contracción.
6. Calcular para cada contracción:
   - duración;
   - RMS de la señal (respecto a la media del reposo);
   - $SNR = 20\log_{10}(RMS_{contracción}/RMS_{reposo})$.
7. Obtener el periodo promedio entre contracciones breves (diferencia entre inicios).
8. Estimar el espectro de potencia en reposo y en la contracción sostenida:
   - frecuencia mediana;
   - presencia de interferencia de la red (60 Hz y armónicos).
9. Evaluar línea basal, distinción contracción/reposo, interferencia de red, artefactos
   y ancho de banda.
10. Comparar los dos registros justificando las diferencias desde el punto de vista instrumental.

## Importante

Los dos sistemas no miden en las mismas unidades (mV en Vernier, cuentas del ADC en Arduino),
así que **las amplitudes no son directamente comparables**. Lo que sí se puede comparar es
lo que no depende de la escala: duración y periodo de las contracciones, SNR, contenido en
frecuencia y fracción de la potencia que es interferencia.

Una diferencia entre dos registros no significa automáticamente que uno esté mal. Debe
revisarse qué cambió: sensor, ancho de banda, colocación de electrodos, referencia,
alimentación, cables, frecuencia de muestreo o cadena de adquisición.
