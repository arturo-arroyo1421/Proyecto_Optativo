# Reporte comparativo EEG

## Equipo

- Integrantes: equipoA (integrantes registrados en el repositorio)
- Fecha: sesión de adquisición 24/09/2026
- Commit final: el hash se entrega en Classroom (un commit no puede contener su propio hash)

## 1. Configuración

| Parámetro | PhysioNet | BIOPAC | Backyard Brains |
|---|---|---|---|
| Registro / sujeto codificado | `eegmmidb` — `S001R02.edf` (sujeto anónimo de la base) | Sujeto experimental S1 (`CH1_Crudo_mV`, ojos cerrados y ojos abiertos) | Sujeto experimental S1 (`backyard_equipoA_01.aac`) |
| Montaje / derivación (10-20) | Ubicación exacta de referencia no especificada por la base | Sistema internacional 10-20 | Sistema internacional 10-20  |
| Frecuencia de muestreo (Hz) | 160 Hz | 500 Hz | 44 100 Hz |
| Unidades | µV | µV | µV |
| Filtros conocidos | Pasa-banda (0.5–40 Hz) | Pasa-banda (0.5–40 Hz) + filtros analógicos del módulo EEG100C | Pasa-banda (0.5–40 Hz) |
| Duración analizada (s) | 10 s (ventana 10.0–20.0 s de 61 s totales) | 10 s por condición (5.0–15.0 s ojos cerrados; 10.0–20.0 s ojos abiertos) | 10 s (ventana 2.0–12.0 s del registro) |

## 2. Evaluación comparativa de calidad de señal

| Parámetro | PhysioNet | BIOPAC | Backyard Brains |
|---|---:|---:|---:|
| Amplitud pico a pico típica ($\mu\text{V}$) | ~250–350 µV | ~15–20 µV | ~1–2 µV (tramo estable); ~45–55 µV (en eventos/picos) |
| Estabilidad de línea basal (1–3) | 3 | 2 | 2 |
| Claridad del ritmo Alfa / actividad objetivo (1–3) | 3 | 1 | 1 |
| Ruido de red ($60\text{ Hz}$) y alta frecuencia (1–3) | 3 | 3 | 3 |
| Artefactos oculares (EOG) / musculares (EMG) (1–3) | 3 | 2 | 1 |

## 3. Discusión

**1. ¿Por qué los registros experimentales (BIOPAC y Backyard Brains) se ven tan distintos al de PhysioNet?**

Por las condiciones de captura y la relación entre señal y ruido. PhysioNet es un registro de referencia muy limpio en el canal `Oz..` (~300 µV pico a pico), donde el ritmo Alfa domina claramente en 10.5 Hz (59.19 %). En BIOPAC la señal medida es mucho más pequeña (~15–20 µV), por lo que las variaciones lentas de línea basal pesan más en el espectro (Delta ~48.5 % con ojos cerrados y ~36.2 % con ojos abiertos), aunque sí se nota el aumento de Beta (de ~20.0 % a ~27.8 %) al abrir los ojos. En Backyard Brains, los primeros segundos son casi planos (~1–2 µV) y después aparecen cinco picos grandes (45–55 µV) por parpadeos que concentran casi toda la energía alrededor de 2 Hz.

**2. ¿Son directamente comparables las amplitudes absolutas entre PhysioNet, BIOPAC y Backyard Brains? Justifique.**

No. Si bien las tres gráficas están en µV, cada equipo tiene distinta amplificación, resolución y contacto con el sujeto. PhysioNet permite trabajar con datos calibrados de una base pública (~300 µV), en BIOPAC la amplitud (~15–20 µV) depende del contacto de los electrodos sobre el cuero cabelludo y de la ganancia del módulo `EEG100C`, y Backyard Brains guarda la señal como audio (`.aac`), por lo que sus µV dependen de una conversión de software y no de un amplificador.

**3. ¿Qué diferencias pueden atribuirse a la cadena de adquisición y al ancho de banda de los filtros?**

Las tres señales se filtraron en Python. Sin embarho, existe una diferencia debida al hardware de cada equipo y el muestreo que posee cada uno.


## 4. Figuras

![PhysioNet](../resultados/equipoA_physionet.png)

*Figura 1. PhysioNet, registro `S001R02` (canal `Oz..`, 160 Hz): ventana de 10 s y espectro de Welch con dominancia clara en la banda Alfa (10.5 Hz, 59.19 %).*

![BIOPAC](../resultados/equipoA_biopac.png)

*Figura 2. BIOPAC, sujeto S1 (`CH1_Crudo_mV`, 500 Hz): comparación entre ojos cerrados (5–15 s) y ojos abiertos (10–20 s), con predominio en Delta y aumento de Beta al abrir los ojos.*

![Backyard Brains](../resultados/equipoA_backyard_brains.jpg)

*Figura 3. Backyard Brains, sujeto S1 (`backyard_equipoA_01.aac`): trazo de 10 s (2–12 s) con tramo basal de baja amplitud seguido de cinco picos por parpadeo que concentran el espectro en Delta (~2 Hz).*

## 5. Conclusión instrumental

Al realizar el mismo procesamiento, se comprobó que cada equipo tiene diferentes alcances. PhysioNet sirvió como referencia limpia para observar el ritmo Alfa (10.5 Hz); BIOPAC permitió comparar ojos cerrados y abiertos en el mismo sujeto con muestreo estable (500 Hz) y Backyard Brains resultó útil para captar eventos de mayor sensibilidad.
