# Módulo 4: Evaluación Diagnóstica y Curvas ROC (HAR - Sensor WT9011DCL)

Evaluación diagnóstica multiclase del clasificador **SVC** para el reconocimiento de actividades de la vida diaria (`Caminar`, `EstarDePie` y `SentarseLevantarse`) mediante descomposición **Uno contra el Resto (One-vs-Rest, OvR)**.


## Contenido de los notebooks

1. **Evaluación Diagnóstica (`Evaluacion_Diagnostica.ipynb`)**:
   - Carga del modelo `Modelo.pkl` y procesamiento de 141 ventanas de prueba (47 por clase) usando `Procesamiento.py`.
   - Generación de la matriz de confusión multiclase ($3 \times 3$).
   - Cálculo de métricas diagnósticas OvR: Sensibilidad ($Se$), Especificidad ($Sp$), VPP, VPN y exactitud por clase.
   - Comparación de desempeño entre segmentos estacionarios ($n = 123$) y de transición/borde ($n = 18$).

2. **Curvas ROC e Índice de Youden (`Curvas_ROC_Youden.ipynb`)**:
   - División estratificada en subconjunto de ajuste ($50\%$) y validación ($50\%$).
   - Obtención de puntajes continuos de probabilidad (`predict_proba`) para construir curvas ROC OvR.
   - Determinación del punto de operación óptimo mediante el Índice de Youden ($J_{\max} = Se + Sp - 1$).

3. **Detector óptico LDR (`03_Detector_LDR_VP_FN_FP_VN.ipynb`)**:
   - Aplica el mismo marco diagnóstico a un **detector físico**: una LDR leída por Arduino decide si un LED de interés está encendido (`ADC > umbral`), y la referencia es el estado del LED ordenado por Arduino.
   - Usa los ensayos registrados con la interfaz Qt (`Detector_LDR/`, sesión del 27/10/2026): matrices VP/FN/FP/VN, Se, Sp, VPP, VPN y exactitud por sesión.
   - Como el CSV guarda la lectura ADC, reconstruye las curvas **ROC** y **Precisión–Recall** y el umbral de Youden para cualquier umbral.

## Resultados Principales

El clasificador SVC alcanzó una **exactitud global de 86.52%** ($122/141$ ventanas clasificadas correctamente) sobre el conjunto de prueba.

### 1. Métricas Diagnósticas Uno contra el Resto (OvR)

| Actividad ($D^+$) | VP | FN | FP | VN | Sensibilidad ($Se$) | Especificidad ($Sp$) | VPP / Precisión | VPN | Exactitud OvR |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **`Caminar`** | 46 | 1 | 0 | 94 | 97.87% | 100.00% | 100.00% | 98.95% | 99.29% |
| **`EstarDePie`** | 33 | 14 | 4 | 90 | 70.21% | 95.74% | 89.19% | 86.54% | 87.23% |
| **`SentarseLevantarse`** | 43 | 4 | 15 | 79 | 91.49% | 84.04% | 74.14% | 95.18% | 86.52% |

### 2. Análisis de Curvas ROC e Índice de Youden ($J_{\max}$)

| Clase ($D^+$) | $J_{\max}$ (Youden) | Sensibilidad óptima ($TPR$) | Especificidad óptima ($1 - FPR$) |
| :--- | :---: | :---: | :---: |
| **`Caminar`** | 1.0000 | 100.00% | 100.00% |
| **`EstarDePie`** | 0.8298 | 100.00% | 82.98% |
| **`SentarseLevantarse`** | 0.7826 | 78.26% | 100.00% |

*(Las gráficas detalladas y tablas completas se encuentran disponibles en la carpeta `resultados/`).*

### 3. Detector óptico LDR (VP, FN, FP, VN)

Sesiones de evaluación completas (umbral bloqueado durante cada sesión):

| Sesión | Umbral ADC | VP | FN | FP | VN | $Se$ | $Sp$ | VPP | VPN | Exactitud |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `123306` | 15 | 8 | 8 | 8 | 8 | 50.0% | 50.0% | 50.0% | 50.0% | 50.0% |
| `123634` | 5 | 8 | 8 | 9 | 10 | 50.0% | 52.6% | 47.1% | 55.6% | 51.4% |
| `124923` | 35 | 5 | 6 | 5 | 9 | 45.5% | 64.3% | 50.0% | 60.0% | 56.0% |
| `125307` | 15 | 9 | 5 | 8 | 11 | 64.3% | 57.9% | 52.9% | 68.8% | 60.6% |
| **Todas las sesiones** ($n = 137$) | varios | 39 | 28 | 31 | 39 | 58.2% | 55.7% | 55.7% | 58.2% | 56.9% |

Usando la lectura ADC como puntaje: **AUC-ROC = 0.550**, AP = 0.505; umbral de Youden **ADC > 16** ($J = 0.358$; $Se = 68.7\%$, $Sp = 67.1\%$).

## Conclusiones

- **Alta separabilidad en locomoción (`Caminar`):** Gracias a su patrón cinemático periódico, `Caminar` logró una discriminación casi perfecta ($Se = 97.87\%$, $Sp = 100\%$, $J_{\max} = 1.0000$).
- **Solapamiento postura-transición:** Los principales errores ocurrieron entre `EstarDePie` ($14$ FN) y `SentarseLevantarse` ($15$ FP) debido a su similitud biomecánica durante el reposo post-movimiento.


- **Detector LDR — el error está en el sensor, no en el umbral:** el LED de interés sólo sube la lectura a ~17–22 cuentas, mientras que la luz interferente con el LED apagado llega a cientos (**FP**), y el LED tapado o alejado baja a 0–8 (**FN**). La LDR mide cuánta luz recibe, no de qué fuente viene, por eso ningún umbral único separa las clases (AUC ≈ 0.55, frente a AUC ≈ 1 para `Caminar`). Mejoras posibles: modular el LED, limitar el campo de visión o filtrar ópticamente por longitud de onda.
- **Limitación del detector LDR:** los ensayos se registraron en bloques de ~8 lecturas consecutivas de la misma condición, por lo que no son independientes; el umbral de Youden se calculó sobre los mismos datos (sin conjunto de validación separado).


## Requisitos y ejecución

1. Instalar dependencias:
   ```bash
   pip install numpy pandas matplotlib scikit-learn scipy joblib
   ```
2. Asegurar que `Modelo.pkl`, `Procesamiento.py` y la carpeta `Datos_Prueba/` se encuentren accesibles en el directorio de ejecución y correr ambos notebooks en orden.
3. El notebook del detector LDR sólo necesita la carpeta `Detector_LDR/ensayos/`. Para repetir la adquisición, seguir `Detector_LDR/README.md` (requiere además `PySide6` y `pyserial`).