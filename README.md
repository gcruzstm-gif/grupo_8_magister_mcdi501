# Grupo_8_magister_mcdi501

**Asignatura:** MCDI501 — Estadística Computacional para la Toma de Decisiones
**Docente:** Jean Paul Maidana González
**Dataset:** Chronic Kidney Disease ([UCI Machine Learning Repository, ID 336](https://archive.ics.uci.edu/dataset/336/chronic+kidney+disease))

**Integrantes:**

1. Giuliano Garcés
2. Cristopher Contreras
3. Gabriel Cruz
4. Ana Hermosilla

## Descripción y Contexto

Este proyecto contiene el código reproducible y los informes técnicos de la Evaluación Formativa 1, la Evaluación Sumativa 1 y la Evaluación Sumativa 2 (validación, simulación y remuestreo de los resultados de la Sumativa 1). El estudio analiza **400 pacientes** de un hospital en la India con **24 mediciones clínicas** (exámenes de sangre, análisis de orina y antecedentes médicos) junto con su diagnóstico final (`ckd` o `notckd`).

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
│   ├── descriptiva.py                   # Tablas de resumen, asimetría, frecuencias y gráficos
│   ├── inferencia.py                    # Estimación de IC 95% (t de Student, estadísticos de orden y Wald/Wilson)
│   └── pruebas.py                       # Contrastes bilaterales (Welch, Chi-cuadrado, Mann-Whitney, Spearman)
├── formativa1/
│   ├── Formativa1_CKD_Codigo.ipynb      # Cuaderno de la Formativa 1 con el flujo completo del análisis
│   ├── Formativa1_CKD_Informe.tex       # Informe técnico en LaTeX (plantilla oficial del curso)
│   ├── Formativa1_CKD_Informe.pdf       # Informe compilado (entregable en Canvas)
│   ├── logo_unab.png                    # Logo de la portada (archivo fijo, no se regenera)
│   └── figuras/                         # Figuras del informe, exportadas a partir de los gráficos del notebook
├── sumativa1/
│   ├── Sumativa1_CKD_Codigo.ipynb       # Cuaderno de la Sumativa 1 (amplía el de la Formativa 1 y guarda las figuras del informe)
│   ├── Sumativa1_CKD_Informe.tex        # Informe técnico en LaTeX (plantilla oficial del curso)
│   ├── Sumativa1_CKD_Informe.pdf        # Informe compilado (entregable en Canvas)
│   ├── logo_unab.png                    # Logo de la portada (archivo fijo, no se regenera)
│   └── figuras/                         # Figuras del informe, guardadas automáticamente por Sumativa1_CKD_Codigo.ipynb
├── sumativa2/
│   ├── Sumativa2_CKD_Codigo.ipynb       # Cuaderno de la Sumativa 2 (bootstrap, permutación, Monte Carlo, robustez y reporte para S3)
│   ├── Sumativa2_CKD_Informe.tex        # Informe técnico de la Sumativa 2 en LaTeX
│   ├── Sumativa2_CKD_Informe.pdf        # Informe compilado (entregable en Canvas)
│   ├── resultados_validados.csv         # Reporte de resultados validados (entrada directa de la Sumativa 3)
│   ├── resultados_validados.md          # Mismo reporte en formato legible, con recomendaciones para S3
│   ├── logo_unab.png                    # Logo de la portada (archivo fijo, no se regenera)
│   └── figuras/                         # Figuras del informe, guardadas automáticamente por Sumativa2_CKD_Codigo.ipynb
├── formativa2/
│   ├── Rubrica.txt                      # Instrucciones y rúbrica de la Formativa 2
│   ├── Formativa2_CKD_Codigo.ipynb      # Cuaderno de la Formativa 2 (regresión logística, matriz de confusión, ROC/AUC)
│   ├── notas.md                         # Decisiones tomadas y explicación sencilla de lo implementado
│   ├── Formativa2_CKD_Informe.tex       # Informe opcional en LaTeX (plantilla oficial del curso, 7 páginas)
│   ├── Formativa2_CKD_Informe.pdf       # Informe compilado
│   ├── logo_unab.png                    # Logo de la portada
│   └── figuras/                         # Figuras guardadas automáticamente por Formativa2_CKD_Codigo.ipynb
├── requirements.txt                     # Dependencias con versión fija
└── README.md
```

## Requisitos y Ejecución

### Dependencias principales

* Python 3.11 o superior (el proyecto se desarrolla con Python 3.13)
* `numpy`, `pandas`, `scipy`, `matplotlib` y `jinja2`
* `ipykernel` / `jupyterlab` para ejecutar los cuadernos

Las versiones exactas están en `requirements.txt`.

### Instrucciones de uso

1. Clona este repositorio y mantén intacta la estructura de carpetas `data/` y `src/`.
2. Crea y activa un entorno virtual en la raíz del repositorio (no guardes archivos del proyecto dentro de `.venv/`):

   ```powershell
   python -m venv .venv
   .venv\Scripts\Activate.ps1
   pip install -r requirements.txt
   ```

   Cada evaluación tiene su propia carpeta (`formativa1/`, `sumativa1/`, `sumativa2/`) con su cuaderno, su informe y sus figuras. Los cuadernos ubican solos la raíz del repositorio (la primera carpeta hacia arriba que contiene `src/` y `data/`), así que funcionan tanto abiertos desde su carpeta como desde la raíz, y siempre leen y escriben en `data/` y en la carpeta de su evaluación.

3. Abre `formativa1/Formativa1_CKD_Codigo.ipynb` y `sumativa1/Sumativa1_CKD_Codigo.ipynb`, selecciona el kernel de `.venv` y ejecuta las celdas en orden. Cada cuaderno regenera `data/processed/ckd_limpio.csv`, las tablas estadísticas y las figuras. El de la Sumativa 1 además guarda las figuras del informe en `sumativa1/figuras/`, que se deben generar antes de compilar ese informe.
4. Abre `sumativa2/Sumativa2_CKD_Codigo.ipynb` y ejecútalo después del de la Sumativa 1 (lee `data/processed/ckd_limpio.csv` sin volver a limpiarlo). Tarda menos de un minuto (lo más lento son las permutaciones de Mann-Whitney), usa `SEED = 42` reiniciada en cada sección y `B = 10.000`, guarda las figuras en `sumativa2/figuras/` y regenera `sumativa2/resultados_validados.csv` y `.md`.

### Compilar el informe LaTeX

Los informes usan la plantilla oficial del curso y se compilan con `pdflatex`. Las carpetas `formativa1/`, `sumativa1/` y `sumativa2/` son autocontenidas: en cada una, el `.tex`, `logo_unab.png` y `figuras/` deben quedar juntos.

* **VS Code:** con la extensión *LaTeX Workshop* y una distribución de LaTeX instalada (MiKTeX o TeX Live), abre `formativa1/Formativa1_CKD_Informe.tex`, `sumativa1/Sumativa1_CKD_Informe.tex` o `sumativa2/Sumativa2_CKD_Informe.tex` y guarda (`Ctrl+S`) para compilar; `Ctrl+Alt+V` muestra el PDF.

* **Terminal:**

  ```powershell
  cd formativa1
  pdflatex Formativa1_CKD_Informe.tex
  pdflatex Formativa1_CKD_Informe.tex   # segunda pasada para el índice
  cd ..\sumativa1
  pdflatex Sumativa1_CKD_Informe.tex
  pdflatex Sumativa1_CKD_Informe.tex    # segunda pasada para el índice
  cd ..\sumativa2
  pdflatex Sumativa2_CKD_Informe.tex
  pdflatex Sumativa2_CKD_Informe.tex    # segunda pasada para el índice
  ```

* **Overleaf:** *New Project → Upload Project* y sube la carpeta del informe (`formativa1/`, `sumativa1/` o `sumativa2/`) comprimida en `.zip`.

Los archivos temporales de LaTeX (`.aux`, `.log`, `.toc`, etc.) están excluidos en `.gitignore`; solo se versionan el `.tex`, el `.pdf`, el logo y las figuras.

## Decisiones Técnicas y Metodológicas

Para garantizar la reproducibilidad (`SEED = 42`), el rigor clínico y la validez estadística frente a las particularidades del dataset (`n = 400`, 24 variables clínicas y diagnóstico `ckd`/`notckd`), se tomaron siete decisiones documentadas en el cuaderno:

1. **Estandarización y limpieza de etiquetas:** Se renombraron las 25 columnas mediante `diccionario_variables.csv` y se sanearon cadenas con tabulaciones/espacios residuales (`\t`) que fragmentaban categorías (ej. `ckd\t` vs. `ckd`).
2. **Tipificación estadística explícita:** Las mediciones de tira reactiva (`densidad_orina`, `albumina_orina`, `glucosa_orina`) se modelaron como **categóricas ordinales**, diferenciándolas de las 11 variables numéricas y las 10 nominales.
3. **Depuración de valores clínicamente imposibles:** Tras verificar la ausencia de registros duplicados, se reemplazaron por `NaN` 4 valores: sodio en `4.5 mEq/L`, potasio en `39` y `47 mEq/L` y, en el mismo paciente del sodio, una creatinina de `76 mg/dl` que pertenece a un registro con valores desplazados una columna. Se conservaron los valores extremos reales propios de estadios avanzados de enfermedad renal crónica (ERC).
4. **Manejo de datos faltantes mediante casos completos por análisis:** Solo el 39.2% de los pacientes (157/400) posee registros completos en todas las variables. Se descartó la imputación simple en esta etapa porque subestimaba artificialmente la desviación estándar (hasta en 18%) y estrechaba los IC al 95% (hasta en 33%). Cada cálculo utiliza los casos disponibles reportando su tamaño muestral efectivo ($n$).
5. **Elección de estadísticos según asimetría:** Se aplicó el umbral $|\text{asimetría}| > 1$ para decidir entre resúmenes paramétricos (**media y DE**) o robustos (**mediana y RIC**), evitando distorsiones en marcadores altamente sesgados como creatinina sérica, urea y glucosa. La curtosis en exceso (0 en una distribución normal) refuerza esta decisión: la creatinina (`37.1`), la urea (`9.4`) y la presión arterial (`8.7`) tienen colas muy pesadas, por lo que su media y su DE quedan dominadas por unos pocos pacientes extremos, mientras que la edad y las variables hematológicas tienen curtosis cercana a 0.
6. **Spearman como coeficiente de correlación principal:** Por la asimetría de varias variables y la conservación de los atípicos, se usa la correlación de Spearman, con Pearson solo como contraste.
7. **Escala logarítmica solo en los gráficos:** Creatinina y urea se dibujan con eje logarítmico para poder ver su distribución; los cálculos se mantienen en la escala original.

Además, el análisis separa las secuelas del daño renal (anemia, creatinina y urea elevadas) de los **factores de riesgo previos** (edad, presión arterial y glucosa), y centra en estos últimos los intervalos de confianza, las pruebas de hipótesis bilaterales y el cálculo de tamaños del efecto, por su utilidad para el tamizaje preventivo.

**Nivel de significancia:** se usa $\alpha = 0.05$, el estándar en investigación clínica, que equilibra el riesgo de declarar una asociación inexistente (error tipo I) con la capacidad de detectar diferencias reales en una muestra de este tamaño. Como se realizan diez contrastes, se verifica además la corrección de Bonferroni ($p < 0.005$), que todos cumplen.

## Resumen de Hallazgos

### 1. Estimación por Intervalos de Confianza (IC 95%)

* **Proporción de pacientes con ERC:** El **62.5%** de la muestra tiene ERC (IC 95% Wald: `[57.8%, 67.2%]`; Wilson: `[57.7%, 67.1%]`). Esta cifra **no estima la frecuencia de la enfermedad**, porque el reparto de 250 enfermos y 150 controles se definió al construir el conjunto de datos.
* **Proporciones con interpretación clínica:** Entre los pacientes con ERC, el **58.8%** es hipertenso (`[52.7%, 64.9%]`) y el **54.8%** es diabético (`[48.6%, 61.0%]`).
* **Muestra completa:** Edad media de **51.5 años** (`[49.8, 53.2]`, $t$ de Student); medianas de glucosa en sangre **121 mg/dl** (`[117, 125]`), presión arterial **80 mm/Hg** (`[70, 80]`), creatinina sérica **1.3 mg/dl** (`[1.2, 1.5]`) y urea **42 mg/dl** (`[39, 46]`), por estadísticos de orden. Estos valores promedian a dos grupos muy distintos, por lo que las estimaciones principales son las de cada grupo.
* **Comparación entre grupos (`ckd` vs. `notckd`):** En edad, glucosa, creatinina y urea los intervalos de confianza al 95% de ambos grupos no se superponen:
  * **Factores de riesgo:** El grupo `ckd` tiene una edad media de **54.54 años** (`[52.34, 56.74]`) frente a **46.52 años** (`[43.99, 49.05]`) en `notckd`, y una glucosa mediana de **143.5 mg/dl** (`[130, 160]`) frente a **107.5 mg/dl** (`[102, 113]`).
  * **Marcadores de función renal:** Medianas más que duplicadas de creatinina sérica (`2.20` vs. `0.90 mg/dl`) y mayores de urea en sangre (`53.0` vs. `33.0 mg/dl`).
  * **Presión arterial (excepción):** Las medianas son `80` vs. `70 mm/Hg`, pero ambos intervalos van de `70` a `80` y se superponen, porque la presión se registró en múltiplos de 10 mm/Hg. La diferencia se evalúa formalmente con la prueba de Mann-Whitney.

### 2. Contrastes de Hipótesis y Correlaciones

* **Edad y tramos etarios:** Los pacientes con ERC son en promedio **8.03 años mayores** ($t$ de Welch $= 4.721$, $p = 3.44 \times 10^{-6}$, $d = 0.49$). Al estratificar por edad ($\chi^2 = 33.68$, $V = 0.29$), la proporción de ERC sube de **41%** en menores de 40 años a **78%** en pacientes de 60 años o más. Como esos porcentajes dependen del reparto 250/150 fijado en el diseño, la Sumativa 1 agrega la **razón de odds**, que no depende de él: las chances de ERC son **3.35 veces mayores desde los 60 años** (IC 95% de Woolf: `[2.11, 5.31]`).
* **Factores modificables ($U$ de Mann-Whitney):** Quienes padecen ERC registran medianas significativamente mayores de **glucosa en sangre** (`143.5` vs. `107.5 mg/dl`; $U = 22813.0$, $p = 2.35 \times 10^{-15}$, $r_{\text{biserial}} = 0.49$) y **presión arterial** (`80.0` vs. `70.0 mm/Hg`; $U = 23643.5$, $p = 1.57 \times 10^{-8}$, $r_{\text{biserial}} = 0.33$).
* **Relación con la función renal (Spearman $\rho$):** Edad, presión arterial y glucosa presentan correlaciones positivas significativas ($p < 0.001$) pero de intensidad débil a moderada con creatinina ($\rho$ entre `0.301` y `0.359`) y urea ($\rho$ entre `0.184` y `0.309`), acompañando al deterioro renal sin explicarlo de forma aislada.

### 3. Implicaciones y Limitaciones

* **Recomendación para modelamiento:** Edad ($\ge 60$ años), glucosa en sangre y presión arterial —junto con antecedentes de hipertensión y diabetes— son variables que se obtienen en una consulta de rutina, y dos de ellas (glucosa y presión arterial) son modificables; por eso son idóneas para priorizar tamizaje e integrar el modelo predictivo de las siguientes etapas.
* **Limitaciones del alcance:** Estudio transversal de un solo centro hospitalario (establece asociación, no causalidad ni riesgo futuro); grupo `notckd` compuesto exclusivamente por controles sin hipertensión, diabetes ni anemia (lo que amplifica las brechas entre grupos); datos faltantes concentrados en pacientes `ckd` (no MCAR); y posible confusión por edad sobre presión arterial y glucosa que deberá controlarse de forma multivariada.

## Sumativa 2: validación, simulación y remuestreo

El cuaderno `sumativa2/Sumativa2_CKD_Codigo.ipynb` valida los resultados de la Sumativa 1 sin sus supuestos distribucionales, con 10.000 remuestras, permutaciones o iteraciones en cada procedimiento:

1. **Bootstrap (IC percentil y BCa) de 10 parámetros por grupo y de las proporciones de S1:** los IC de S1 quedan validados en edad, glucosa, creatinina y urea. Se usó la función BCa del apunte con corrección de empates, porque `scipy.stats.bootstrap` devuelve `nan` en la presión y la urea. La mediana de la presión es un estimador de baja resolución, porque se registró de 10 en 10 mmHg. Las proporciones de hipertensión (58.8%) y diabetes (54.8%) en `ckd` también quedan validadas: el bootstrap difiere del IC de Wald en 0.002 como máximo.
2. **Test de permutación** de la *t* de Welch (edad), de las Mann-Whitney (glucosa y presión) y del $\chi^2$ tramo etario × diagnóstico: $p \approx 0.0001$ en las cuatro, por lo que se confirma el rechazo de $H_0$ de S1. Además, el **IC bootstrap estratificado de la OR de 60+** (3.35) da `[2.16, 5.57]` (percentil) y `[2.12, 5.40]` (BCa), cercano al de Woolf de S1 (`[2.11, 5.31]`).
3. **Estabilidad de cinco correlaciones de Spearman:** las cinco son robustas en la muestra total (ningún IC incluye el 0).
4. **Monte Carlo de la regla "tamizar desde los 60 años":** el VPP baja de 79% en la muestra a 25% con una prevalencia de 13%. La regla deja sin detectar a cerca del 51% de los enfermos, pero reduce a casi la mitad los exámenes por caso detectado. La convergencia se verifica con el EE de Monte Carlo y con cinco semillas. El **análisis de sensibilidad** muestra que el VPP depende sobre todo de la proporción de enfermos (rango de 38 puntos) y, entre los parámetros de S1, de $p_0$, estimado con los controles (12 puntos), más que de $p_1$ (5 puntos).
5. **Robustez (jackknife, exclusión de atípicos y correlaciones dentro de cada grupo):** las diferencias entre grupos son robustas. En cambio, las correlaciones con la urea dependen de pacientes extremos, y dentro de `ckd` solo persisten edad–creatinina y presión–creatinina. La fila 148 (creatinina 48.1 mg/dl con urea 26) es un probable error de registro.
6. **Insumos para S3 (faltantes y colinealidad):** los faltantes se concentran en los enfermos (15% a 50% en `ckd` frente a menos de 5% en `notckd`), por lo que no son aleatorios. El VIF preliminar de hemoglobina (5.04) y hematocrito (4.96) está en el límite de 5.

El **reporte de resultados validados** para la Sumativa 3 está en [`sumativa2/resultados_validados.md`](sumativa2/resultados_validados.md) y, en formato tabular, en `resultados_validados.csv`. Ambos los genera la sección 6 del cuaderno. Incluyen los parámetros robustos (con proporciones y OR), las pruebas validadas, las correlaciones estables, la simulación y su análisis de sensibilidad, los faltantes y el VIF, las observaciones influyentes y las recomendaciones metodológicas.

## Formativa 2: modelamiento predictivo

El cuaderno `formativa2/Formativa2_CKD_Codigo.ipynb` ajusta una regresión logística con tres factores de riesgo de una consulta de rutina (edad, presión arterial y glucosa), seleccionados con los resultados de S1 y S2 (leídos de `sumativa2/resultados_validados.csv`). Requiere `statsmodels` (`pip install -r requirements.txt`).

* **Preparación:** partición estratificada 70/30 (`SEED = 42`), imputación por la mediana del entrenamiento y estandarización ajustada con el entrenamiento.
* **Exclusiones:** hipertensión y diabetes producen separación casi completa (ningún control las tiene), y creatinina, urea y hemoglobina son secuelas de la ERC.
* **Resultados en prueba:** AUC = 0,817 (IC 95% bootstrap [0,74; 0,89]); accuracy 0,74, precision 0,80, recall 0,79, F1 0,79 y especificidad 0,67. La glucosa (OR = 3,5 por 50 mg/dl) y la presión (OR = 1,9 por 10 mmHg) son significativas, y la edad no lo es al ajustar por ellas (p = 0,069). Los VIF están cerca de 1.
* Las decisiones y su justificación están explicadas en [`formativa2/notas.md`](formativa2/notas.md).
