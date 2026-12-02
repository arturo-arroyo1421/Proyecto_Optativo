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

**1. ¿En cuál registro fue más sencillo identificar los QRS? ¿Por qué?**

Los QRS se identificaron con mayor facilidad en PhysioNet y en BIOPAC. En PhysioNet la onda R
(2.93 mV) supera por mucho al resto de la señal y la línea basal se mantiene estable durante los
10 s. En BIOPAC cada complejo tiene una morfología rS bien definida (R ≈ 0.7 mV, S ≈ −1.1 mV) y
las ondas P y T también son visibles; esto se debe a que el ECG100C trabajó con ganancia de 2000,
resolución de 0.15 µV y un ancho de banda de hasta 150 Hz, suficiente para conservar la forma
aguda del QRS. En Vernier la identificación fue más difícil: en la señal `EKG` la R (≈ 0.39 mV)
es apenas más alta que la onda T (≈ 0.3 mV), y el QRS se reconoció sobre todo por la S profunda
y por lo angosto de la espiga.

**2. ¿Son directamente comparables las frecuencias cardíacas de PhysioNet y los voluntarios? Justifique.**

No. El registro 16265 de la NSRDB corresponde a otra persona, registrada en otras condiciones y
con otro equipo, por lo que su FC de 97.3 lpm no tiene por qué coincidir con la del sujeto S1.
En cambio, BIOPAC y Vernier sí registraron al mismo sujeto y sus FC son consistentes entre sí
(77.9 y 80.7 lpm); la diferencia de 2.8 lpm es menor que la desviación estándar de BIOPAC
(6.6 lpm). Aun así, los registros no fueron simultáneos. La mayor variabilidad de BIOPAC no
parece un problema del equipo: los intervalos R–R se acortan de 0.83 a 0.66 s y después vuelven
a alargarse hasta 0.88 s, un patrón cíclico compatible con la arritmia sinusal respiratoria.
Vernier, con sólo 5 s y 6 intervalos, no alcanza a cubrir un ciclo respiratorio completo, por lo
que su DE más baja (2.8 lpm) no indica necesariamente un ritmo más estable.

**3. ¿Son directamente comparables las amplitudes de R? Justifique.**

No. Las tres fuentes están en mV, pero la amplitud de R depende de la derivación, de la posición
exacta de los electrodos, de la anatomía del sujeto y de los filtros aplicados. PhysioNet es otro
sujeto y su canal ECG1 no especifica la derivación, así que sus 2.93 mV no pueden compararse con
los voluntarios. Entre BIOPAC (0.73 mV) y Vernier (0.39 mV), aunque se trata del mismo sujeto y
de la misma derivación DII, parte de la diferencia la introduce el propio procesamiento: en la
señal cruda de Vernier la R mide 0.57 mV, de modo que el pasa-bajas de 16 Hz la redujo cerca de
32 %. La diferencia restante (0.73 frente a 0.57 mV) puede deberse a que los electrodos no se
colocaron exactamente en el mismo sitio en ambas sesiones, algo que no se registró.

**4. ¿Qué diferencias pueden explicarse por la derivación o colocación de electrodos?**

La morfología del QRS es la diferencia más clara. En una DII típica la R es la deflexión
dominante; sin embargo, en BIOPAC y en Vernier la S es tan profunda o más que la R. Esto sugiere
que los electrodos no quedaron en la posición estándar de extremidades (por ejemplo, que se
colocaron sobre el torso) o que el eje eléctrico del sujeto es particular. Como la ubicación
exacta no se anotó, no es posible distinguir entre ambas explicaciones. La colocación también
explica parte de la diferencia de amplitud entre BIOPAC y Vernier, y la R alta de PhysioNet se
debe tanto a que es otro sujeto como a que su canal corresponde a una derivación desconocida.

**5. ¿Qué diferencias pueden atribuirse a la cadena de adquisición?**

La frecuencia de muestreo determina la resolución temporal. A 128 Hz (PhysioNet) cada muestra
dura 7.8 ms, y por eso los intervalos R–R toman sólo unos pocos valores (0.602, 0.609, 0.617 s…)
y la señal se ve escalonada; BIOPAC (500 Hz, 2 ms) y Vernier (200 Hz, 5 ms) describen el QRS con
más detalle. La resolución de amplitud (5, 0.15 y 1.2 µV) no fue limitante en ningún caso, pues
es mucho menor que la amplitud de la señal. La diferencia más importante está en los filtros:
BIOPAC deja pasar hasta 150 Hz, conserva la forma del QRS y también el rizado fino de alta
frecuencia (calificación 2); Vernier, en cambio, se analizó tras el pasa-bajas digital de 16 Hz
de Logger Pro, que limpia el ruido (calificación 3) pero redondea la punta de la R, reduce su
amplitud y agrega un retardo de unos 15 ms. Ese retardo desplaza todos los R por igual, así que
no afecta los intervalos R–R. Por último, la duración de 5 s en Vernier no es una limitación del
sensor, sino de la configuración del software durante la adquisición.

**6. Antes de aplicar filtrado digital, ¿qué problema intentaría corregir primero en la adquisición?**

En Vernier, lo primero sería configurar Logger Pro para registrar al menos 10 s y analizar la
señal `Potencial` en lugar de la filtrada, ya que el pasa-bajas de 16 Hz altera precisamente la
amplitud que se quiere medir. En ambos sistemas convendría anotar la posición exacta de cada
electrodo, preparar la piel y verificar el contacto antes de grabar: los saltos de línea basal y
la saturación del canal *Chest* de BIOPAC (a los 20, 30 y 35 s) indican un contacto deficiente o
movimiento del electrodo, y ningún filtro digital recupera la parte saturada de una señal.

## 5. Figuras

![PhysioNet](../resultados/equipoA_physionet.png)

*Figura 1. PhysioNet, registro NSRDB 16265 (canal ECG1, 128 Hz): segmento de 10 s con los picos R
marcados y la línea basal (mediana).*

![BIOPAC](../resultados/equipoA_biopac.png)

*Figura 2. BIOPAC, sujeto S1, derivación DII (500 Hz): segmento de 10 s con 13 picos R marcados.
Se observa la morfología rS y la variación cíclica de los intervalos R–R.*

![Vernier](../resultados/equipoA_vernier.png)

*Figura 3. Vernier, sujeto S1, derivación DII: señal `EKG` (pasa-bajas de 16 Hz) durante los 5 s
registrados, con 7 picos R marcados. La R tiene una amplitud cercana a la de la onda T.*

## 6. Conclusión instrumental

Se aplicó un mismo procedimiento a tres fuentes de ECG y se obtuvieron frecuencias cardíacas
consistentes para el sujeto S1 en los dos sistemas experimentales (77.9 y 80.7 lpm), mientras que
el registro de PhysioNet, de otra persona, sirvió para aprender el método y no como valor de
comparación. La práctica mostró que una diferencia entre registros no significa por sí misma que
uno esté mal: la amplitud de R cambió entre sistemas por la colocación de los electrodos y por
el filtrado del software, y el pasa-bajas de Logger Pro mejoró la apariencia de la señal a costa
de reducir la R en cerca de 32 %. Por ello, una buena calificación de ruido no siempre refleja una
mejor adquisición.

También se aprendió que la documentación es parte de la medición. Datos que no se anotaron en la
sesión, como la ubicación exacta de los electrodos o la duración configurada en Vernier, limitaron
después la interpretación, y algunos parámetros (los filtros de BIOPAC y de Logger Pro) tuvieron
que inferirse o medirse a partir de los propios archivos. Para próximas prácticas se propone
registrar la posición de cada electrodo, verificar la configuración del software antes de grabar
y conservar siempre la señal sin filtrar.
