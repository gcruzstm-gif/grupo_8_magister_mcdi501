# Grupo_8_magister_mcdi501

**Asignatura:** MCDI501 — Estadística Computacional para la Toma de Decisiones
**Dataset:** Chronic Kidney Disease ([UCI Machine Learning Repository, ID 336](https://archive.ics.uci.edu/dataset/336/chronic+kidney+disease))

**Integrantes:**

1. Giuliano Garcés
2. Cristopher Contreras
3. Gabriel Cruz
4. Ana Hermosilla

## Descripción y Contexto

Este proyecto contiene el código reproducible que acompaña al informe de la Evaluación Formativa 1. El estudio analiza una cohorte transversal de **400 pacientes** de un hospital en la India con **24 mediciones clínicas** (exámenes de sangre, análisis de orina y antecedentes médicos) junto con su diagnóstico final (`ckd` o `notckd`).

### Problema de decisión

Dado que la enfermedad renal crónica (ERC) suele progresar de forma asintomática, el objetivo es identificar factores de riesgo clínicos y demográficos que permitan priorizar exámenes preventivos para una **detección temprana y personalizada**, respondiendo a tres preguntas guía:

1. ¿Qué factores de riesgo (como edad, presión arterial y glucosa) se asocian a la presencia de enfermedad renal crónica?
2. ¿Cómo se relacionan dichos factores con los marcadores directos de función renal (creatinina sérica y urea)?
3. ¿Qué variables deberían considerarse en un futuro modelo de detección temprana?

> **Alcance del estudio:** Al tratarse de datos transversales (medidos en un único momento cuando ya se conocía el diagnóstico), el análisis permite identificar asociaciones estadísticas con la enfermedad, pero no establecer causalidad ni predecir incidencia futura.

---

## Estructura del Repositorio

```text
├── data/
│   ├── raw/
│   │   └── chronic_kidney_disease.csv   # Dataset original de UCI (inmutable)
│   ├── processed/
│   │   └── ckd_limpio.csv               # Dataset limpio generado por el notebook
│   └── diccionario_variables.csv        # Mapeo de nombres, unidades y tipos de variable
├── src/
│   ├── descriptiva.py                   # Funciones para tablas de resumen, asimetría y gráficos
│   ├── intervalos.py                    # Estimación de IC 95% (t de Student, orden y Wald/Wilson)
│   └── pruebas.py                       # Contrastes bilaterales (Welch, Chi-cuadrado, Mann-Whitney, Spearman)
├── notebook.ipynb                       # Cuaderno principal con el flujo completo del análisis
└── README.md
```

## Requisitos y Ejecución

### Dependencias principales:

* Python 3.10+
* `numpy`
* `pandas`
* `scipy`
* `matplotlib`
* `jupyter`

### Instrucciones de uso:

1. Clona este repositorio y asegúrate de mantener intacta la estructura de carpetas `data/` y `src/`.
2. Instala las dependencias necesarias en tu entorno virtual.
3. Ejecuta las celdas del cuaderno principal de forma secuencial para regenerar `data/processed/ckd_limpio.csv`, las tablas estadísticas y las figuras del informe.

## Decisiones Técnicas y Metodológicas

Para garantizar la reproducibilidad (`SEED = 42`), el rigor clínico y la validez estadística frente a las particularidades del dataset (`n = 400`, 24 variables clínicas y diagnóstico `ckd`/`notckd`), se implementaron seis decisiones fundamentales:

1. **Estandarización y limpieza de etiquetas:** Se renombraron las 25 columnas mediante `diccionario_variables.csv` y se sanearon cadenas con tabulaciones/espacios residuales (`\t`) que fragmentaban categorías (ej. `ckd\t` vs. `ckd`).
2. **Tipificación estadística explícita:** Las mediciones de tira reactiva (`densidad_orina`, `albumina_orina`, `glucosa_orina`) se modelaron como **categóricas ordinales**, diferenciándolas de las 11 variables numéricas y las 10 nominales.
3. **Depuración de valores clínicamente imposibles:** Tras verificar la ausencia de registros duplicados, se reemplazaron por `NaN` 3 errores de digitación incompatibles con la vida (sodio en `4.5 mEq/L` y potasio en `39` y `47 mEq/L`), conservando los valores extremos reales propios de estadios avanzados de enfermedad renal crónica (ERC).
4. **Manejo de datos faltantes mediante casos completos por análisis:** Solo el 39.2% de la cohorte (157/400) posee registros completos en todas las variables. Se descartó la imputación simple en esta etapa porque subestimaba artificialmente la desviación estándar (hasta en 18%) y estrechaba los IC al 95% (hasta en 33%). Cada cálculo utiliza los casos disponibles reportando su tamaño muestral efectivo ($n$).
5. **Elección de estadísticos según asimetría:** Se aplicó el umbral $|\text{asimetría}| > 1$ para decidir entre resúmenes paramétricos (**media y DE**) o robustos (**mediana y RIC**), evitando distorsiones en marcadores altamente sesgados como creatinina sérica, urea y glucosa.
6. **Separación entre consecuencias y factores de riesgo:** Se distinguieron las secuelas del daño renal (anemia, creatinina y urea elevadas) de los **factores de riesgo previos** (edad, presión arterial y glucosa), centrando las pruebas de hipótesis bilaterales ($\alpha = 0.05$) y el cálculo de tamaños del efecto en estos últimos por su utilidad para el tamizaje preventivo.

## Resumen de Hallazgos

### 1. Estimación por Intervalos de Confianza (IC 95%)

* **Prevalencia muestral:** El **62.5%** de los pacientes atendidos presenta ERC (IC 95% Wald: `[57.8%, 67.2%]`; Wilson: `[57.7%, 67.1%]`).
* **Separación total entre grupos (`ckd` vs. `notckd`):** En las seis variables evaluadas, los intervalos de confianza al 95% de ambos grupos no se superponen:
  * **Marcadores de consecuencia:** Los pacientes con `ckd` muestran medias significativamente inferiores de hemoglobina (`10.65` vs. `15.19 g/dl`), hematocrito (`32.94%` vs. `46.34%`) y eritrocitos (`3.95` vs. `5.38 millones/µL`), y medianas más que duplicadas de creatinina sérica (`2.25` vs. `0.90 mg/dl`) y urea en sangre (`53.0` vs. `33.0 mg/dl`).
  * **Edad:** El grupo `ckd` tiene una edad media de **54.54 años** (`[52.34, 56.74]`) frente a **46.52 años** (`[43.99, 49.05]`) en `notckd`.

### 2. Contrastes de Hipótesis y Correlaciones

* **Edad y tramos etarios:** Los pacientes con ERC son en promedio **8.03 años mayores** ($t$ de Welch $= 4.721$, $p = 3.44 \times 10^{-6}$, $d = 0.49$). Al estratificar por edad ($\chi^2$), la proporción de ERC sube de **41%** en menores de 40 años a **78%** en pacientes de 60 años o más.
* **Factores modificables ($U$ de Mann-Whitney):** Quienes padecen ERC registran medianas significativamente mayores de **glucosa en sangre** (`143.5` vs. `107.5 mg/dl`; $U = 22813.0$, $p = 2.35 \times 10^{-15}$, $r_{\text{biserial}} = 0.49$) y **presión arterial** (`80.0` vs. `70.0 mm/Hg`; $U = 23643.5$, $p = 1.57 \times 10^{-8}$, $r_{\text{biserial}} = 0.33$).
* **Relación con la función renal (Spearman $\rho$):** Edad, presión arterial y glucosa presentan correlaciones positivas significativas ($p < 0.001$) pero de intensidad débil a moderada con creatinina ($\rho$ entre `0.305` y `0.359`) y urea ($\rho$ entre `0.184` y `0.309`), acompañando al deterioro renal sin explicarlo de forma aislada.

### 3. Implicaciones y Limitaciones

* **Recomendación para modelamiento:** Edad ($\ge 60$ años), glucosa en sangre y presión arterial —junto con antecedentes de hipertensión y diabetes— son variables de rutina y modificables idóneas para priorizar tamizaje e integrar el modelo predictivo de las siguientes etapas.
* **Limitaciones del alcance:** Estudio transversal de un solo centro hospitalario (establece asociación, no causalidad ni riesgo futuro); grupo `notckd` compuesto exclusivamente por controles sin hipertensión, diabetes ni anemia (lo que amplifica las brechas entre grupos); datos faltantes concentrados en pacientes `ckd` (no MCAR); y posible confusión por edad sobre presión arterial y glucosa que deberá controlarse de forma multivariada.
