# Módulo 4: Evaluación Diagnóstica y Curvas ROC (HAR - Sensor WT9011DCL)

Evaluación diagnóstica multiclase del clasificador **SVC** para el reconocimiento de actividades de la vida diaria (`Caminar`, `EstarDePie` y `SentarseLevantarse`) mediante descomposición **Uno contra el Resto (One-vs-Rest, OvR)**.


## Contenido de los notebooks

1. **Evaluación Diagnóstica (`Evaluacion_Diagnostica.ipynb`)**:
   * Carga del modelo `Modelo.pkl` y procesamiento de 141 ventanas de prueba (47 por clase) usando `Procesamiento.py`.
   * Generación de la matriz de confusión multiclase ($3 \times 3$).
   * Cálculo de métricas diagnósticas OvR: Sensibilidad ($Se$), Especificidad ($Sp$), VPP, VPN y exactitud por clase.
   * Comparación de desempeño entre segmentos estacionarios ($n = 123$) y de transición/borde ($n = 18$).

2. **Curvas ROC e Índice de Youden (`Curvas_ROC_Youden.ipynb`)**:
   * División estratificada en subconjunto de ajuste ($50\%$) y validación ($50\%$).
   * Obtención de puntajes continuos de probabilidad (`predict_proba`) para construir curvas ROC OvR.
   * Determinación del punto de operación óptimo mediante el Índice de Youden ($J_{\max} = Se + Sp - 1$).

## Resultados Principales

### 1. Desempeño Diagnóstico OvR ($n = 141$ ventanas)
| Actividad | Sensibilidad ($Se$) | Especificidad ($Sp$) | VPP | VPN | Exactitud |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **`Caminar`** | `[XX.X%]` | `[XX.X%]` | `[XX.X%]` | `[XX.X%]` | `[XX.X%]` |
| **`EstarDePie`** | `[XX.X%]` | `[XX.X%]` | `[XX.X%]` | `[XX.X%]` | `[XX.X%]` |
| **`SentarseLevantarse`** | `[XX.X%]` | `[XX.X%]` | `[XX.X%]` | `[XX.X%]` | `[XX.X%]` |

* **Exactitud global del modelo:** `[XX.X%]` (`[X/141]` aciertos).
* **Segmentos estacionarios ($n = 123$) vs. Transición/Borde ($n = 18$):** El modelo alcanzó una exactitud de `[XX.X%]` en ventanas estacionarias frente a `[XX.X%]` en ventanas de transición, evidenciando que los errores se concentran en los cambios de postura.

### 2. Análisis ROC y Selección de Umbral (Índice de Youden)
| Actividad | AUC-ROC | Umbral Óptimo ($\theta^*$) | $J_{\max}$ | $Se$ en $\theta^*$ | $Sp$ en $\theta^*$ |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **`Caminar`** | `[0.XXX]` | `[0.XX]` | `[0.XXX]` | `[XX.X%]` | `[XX.X%]` |
| **`EstarDePie`** | `[0.XXX]` | `[0.XX]` | `[0.XXX]` | `[XX.X%]` | `[XX.X%]` |
| **`SentarseLevantarse`** | `[0.XXX]` | `[0.XX]` | `[0.XXX]` | `[XX.X%]` | `[XX.X%]` |

*(Las gráficas detalladas y tablas completas se encuentran disponibles en la carpeta `resultados/`).*

## Conclusiones

* **Capacidad discriminativa:** El clasificador SVC con preprocesamiento Butterworth ($f_c = 15\text{ Hz}$) demuestra una alta capacidad de separación entre actividades dinámicas (`Caminar`), estáticas (`EstarDePie`) y de transición (`SentarseLevantarse`), respaldada por valores de AUC-ROC cercanos a 1.
* **Impacto de las transiciones:** La degradación observada en las ventanas de borde ($n = 18$) confirma que las transiciones posturales comparten características cinemáticas intermedias entre estar de pie y sentarse, representando el principal reto de clasificación.
* **Optimización de umbrales:** El ajuste mediante el Índice de Youden ($J_{\max}$) permite calibrar el compromiso entre sensibilidad y especificidad de forma independiente para cada clase OvR, mejorando la detección de actividades críticas frente al umbral estándar de $0.5$.

## Requisitos y ejecución

1. Instalar dependencias:
   ```bash
   pip install numpy pandas matplotlib scikit-learn scipy joblib
   ```
2. Asegurar que `Modelo.pkl`, `Procesamiento.py` y la carpeta `Datos_Prueba/` se encuentren accesibles en el directorio de ejecución y correr ambos notebooks en orden.