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

## Conclusiones

- **Alta separabilidad en locomoción (`Caminar`):** Gracias a su patrón cinemático periódico, `Caminar` logró una discriminación casi perfecta ($Se = 97.87\%$, $Sp = 100\%$, $J_{\max} = 1.0000$).
- **Solapamiento postura-transición:** Los principales errores ocurrieron entre `EstarDePie` ($14$ FN) y `SentarseLevantarse` ($15$ FP) debido a su similitud biomecánica durante el reposo post-movimiento.


## Requisitos y ejecución

1. Instalar dependencias:
   ```bash
   pip install numpy pandas matplotlib scikit-learn scipy joblib
   ```
2. Asegurar que `Modelo.pkl`, `Procesamiento.py` y la carpeta `Datos_Prueba/` se encuentren accesibles en el directorio de ejecución y correr ambos notebooks en orden.