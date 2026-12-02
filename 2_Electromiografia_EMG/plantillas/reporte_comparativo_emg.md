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

**1. ¿En cuál registro fue más sencillo identificar las contracciones? ¿Por qué?**

En Vernier. Cada contracción se distingue con claridad del reposo, con una SNR de 14.7 dB en las
breves y de 16.9 dB en la sostenida, y menos del 1 % de la potencia en reposo corresponde a la
red eléctrica. En Arduino la señal en reposo no es plana: oscila con unas 180 cuentas pico a
pico por la interferencia, y las contracciones breves sólo se reconocen por los picos que
sobresalen de esa banda (SNR cruda de 2.9 dB). Es probable que por esta razón las contracciones
breves de Arduino resulten más cortas (0.37 frente a 0.45 s): el inicio y el final de cada una
quedan ocultos dentro de la interferencia. En cambio, el periodo entre contracciones fue casi
igual en ambos sistemas (1.10 y 1.07 s), lo que indica que el protocolo se repitió de la misma
forma.

**2. ¿Por qué no pueden compararse directamente las amplitudes de ambos sistemas? ¿Qué dato haría falta para expresar la señal de Arduino en mV en la piel?**

Porque cada sistema reporta una magnitud distinta. Vernier entrega mV calibrados de fábrica,
mientras que Arduino entrega cuentas de un ADC de 10 bits. Con la referencia de 5 V, una cuenta
equivale a unos 4.89 mV a la entrada del ADC, pero ese voltaje ya pasó por todas las etapas del
sensor. Para expresarlo en mV en la piel haría falta la ganancia total del sensor y saber qué
hace cada etapa (por ejemplo, si rectifica la señal o le suma un nivel de offset). Como el modelo
del sensor no se registró, la ganancia tendría que obtenerse de su hoja de datos o medirse
aplicando una señal de amplitud conocida en la entrada de los electrodos. Además, los registros
no fueron simultáneos y la colocación de los electrodos pudo cambiar entre una sesión y otra.

**3. Vernier tiene mejor SNR pero una frecuencia mediana de ~12 Hz; Arduino tiene la frecuencia mediana esperada (~100 Hz) pero casi toda su potencia en reposo es interferencia. ¿Qué elemento de cada cadena de adquisición explica cada resultado?**

En Vernier, el sensor. Se usó el sensor de **ECG** y no uno de EMG, y su ancho de banda está
pensado para el ECG: menos del 1 % de la potencia queda arriba de 100 Hz, por lo que la mayor
parte del espectro de la EMG (≈ 20–450 Hz) se pierde. Ese mismo ancho de banda angosto explica la
buena SNR, porque también deja fuera los 60 Hz y sus armónicos. La señal permite ver *cuándo* hay
contracción, pero no representa la EMG completa. En Arduino ocurre lo contrario: la cadena no
limita la banda (sin las componentes de la red, la frecuencia mediana es de 100.6 Hz, dentro del
intervalo típico de 50–150 Hz), pero tampoco rechaza la interferencia, que se acopla a través de
los cables, de la referencia del sensor o de la alimentación y llega a representar el 99.7 % de
la potencia en reposo.

**4. ¿Por qué la interferencia aparece en 120 Hz y no en 60 Hz? ¿Qué etapa podría producir esa duplicación de frecuencia?**

Cuando una señal de 60 Hz pasa por una rectificación de onda completa, la parte negativa de cada
ciclo se invierte y la forma resultante se repite dos veces por cada periodo de la red, así que su
componente principal queda en 120 Hz. La duplicación podría producirse en el propio sensor, ya que
muchos sensores de EMG de bajo costo incluyen una etapa de rectificación para entregar la
envolvente, o en la fuente que lo alimenta, cuyo rizado después del rectificador también tiene
120 Hz. Que la señal en reposo sea siempre positiva (entre ~0 y ~190 cuentas) es compatible con
una salida rectificada. Sin el modelo del sensor no es posible confirmar cuál de las dos etapas es
la responsable.

**5. ¿Qué diferencias pueden explicarse por la colocación de los electrodos y cuáles por el sensor y la cadena de adquisición?**

La colocación influye en la amplitud de la señal, en qué fibras musculares se registran y en la
contaminación por músculos vecinos. También influye en la cantidad de interferencia que se acopla,
porque esta depende del contacto de los electrodos y de la posición de la referencia. Como no se
anotaron ni el músculo ni la colocación, estas diferencias no pueden cuantificarse. Al movimiento
de los cables o de los electrodos se pueden atribuir el cambio de nivel en Arduino a los 40.3 s y
el cambio de amplitud de la interferencia a los 42 s. En cambio, el sensor y la cadena explican el
contenido en frecuencia (≈ 12 frente a ≈ 100 Hz), las unidades, la diferencia de SNR y la
presencia de 120 Hz. Las duraciones y el periodo de las contracciones dependen sobre todo del
sujeto y del protocolo, y por eso fueron parecidos en ambos sistemas.

**6. Antes de aplicar filtrado digital, ¿qué problema intentaría corregir primero en la adquisición con Arduino?**

La interferencia de la red. El diagnóstico con filtros *notch* muestra su magnitud: al quitar
60 Hz y sus armónicos, la SNR de las contracciones breves sube de 2.9 a 25.9 dB, es decir, la EMG
sí está presente y lo que la oculta es la interferencia. Lo primero sería revisar que el electrodo
de referencia esté bien colocado sobre una zona ósea y conectado a la misma tierra que el Arduino,
trabajar con la laptop desconectada del cargador, usar cables cortos y trenzados, y preparar la
piel para mejorar el contacto. Es preferible eliminar la interferencia en la adquisición y no con
filtros *notch*, porque los armónicos de 60 Hz caen justamente en la banda donde la EMG concentra
su potencia y filtrarlos también quita parte de la señal.

**7. ¿Se puede evaluar fatiga muscular con alguno de los dos registros? Justifique.**

Con Vernier no. La fatiga se reconoce porque la frecuencia mediana disminuye durante una
contracción sostenida, pero en este registro la frecuencia mediana depende del corte del sensor y
no del músculo; por eso el cambio de 11.7 a 19.5 Hz no puede interpretarse. Con Arduino sí es
posible en principio, porque el sistema conserva el espectro de la EMG. Sin la interferencia, la
frecuencia mediana pasó de 98.6 Hz en los primeros 5 s a 106.4 Hz en los últimos, así que no
hay evidencia de fatiga en esta contracción de 20 s, que probablemente no fue lo bastante intensa
ni larga para producirla. Aun así, el resultado se obtuvo después de retirar los armónicos de la
red y con una sola contracción, por lo que sólo es orientativo. Para evaluar fatiga se
necesitaría una contracción más larga, a un porcentaje fijo de la contracción voluntaria máxima,
y un registro sin interferencia.

## 5. Figuras

![Vernier](../resultados/equipoA_vernier.png)

*Figura 1. Vernier, sujeto S1: señal `Potencial` (gris) con su envolvente RMS de 100 ms (azul).
En naranja se muestran las contracciones marcadas y en verde el segmento de reposo de referencia
(16.5–19.5 s).*

![Arduino](../resultados/equipoA_arduino.png)

*Figura 2. Arduino, sujeto S1: señal cruda del ADC (gris) con su envolvente RMS (azul), las
contracciones marcadas (naranja) y el reposo de referencia (verde). La banda gris de 0 a ~190
cuentas, presente durante todo el registro, es la interferencia de la red.*

## 6. Conclusión instrumental

Se registró la EMG del mismo sujeto con dos sistemas siguiendo el mismo protocolo, y ambos
coincidieron en lo que depende del protocolo: el periodo entre contracciones breves (1.10 y
1.07 s) y la duración de la contracción sostenida (18.6 y 20.1 s). En lo demás se comportaron de
manera opuesta. Vernier dio una señal limpia (SNR ≈ 15 dB) porque el sensor de ECG recorta la
banda, pero por esa misma razón perdió el contenido en frecuencia de la EMG. Arduino conservó ese
contenido (frecuencia mediana ≈ 100 Hz), pero la interferencia de la red dominó el registro. Esto
mostró que la SNR por sí sola no basta para juzgar un sistema: también hay que revisar qué parte
de la señal deja pasar.

En cuanto a documentación, la falta de datos como el músculo, la colocación de los electrodos y
el modelo del sensor de Arduino impidió convertir las cuentas a mV y confirmar el origen de la
interferencia en 120 Hz. Revisar los cinco archivos de la sesión antes de elegir uno también fue
necesario, ya que sólo uno estaba completo. Para una siguiente adquisición se propone usar un
sensor diseñado para EMG, corregir la referencia y la alimentación del montaje con Arduino y
anotar en la sesión todos los datos de la configuración.
