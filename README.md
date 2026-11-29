# grupo_8_magister_mcdi501

**MCDI501 · Estadística Computacional **
Magíster en Ciencia de Datos e Inteligencia Artificial · Universidad Andrés Bello

**Grupo 8:** Cristopher Contreras · Gabriel Cruz · Giuliano Garcés · Ana Hermosilla

Repositorio del proyecto del curso: análisis exploratorio, inferencia, simulación y modelamiento predictivo sobre el conjunto de datos *Chronic Kidney Disease* (Enfermedad Renal Crónica, ERC).

---

## Problema de decisión

La enfermedad renal crónica avanza sin síntomas en sus primeras etapas. En atención primaria hay que decidir **a qué pacientes derivar a una evaluación renal completa**, con información incompleta y exámenes de bajo costo. Derivar de más satura la atención especializada; derivar de menos retrasa el diagnóstico.

El proyecto identifica qué indicadores clínicos se asocian al diagnóstico de ERC, cuantifica la incertidumbre de esas asociaciones y, en las fases siguientes, construye y valida un modelo que apoye la decisión.

## Datos

* **Fuente:** Rubini, L., Soundarapandian, P., & Eswaran, P. (2015). *Chronic kidney disease* [Conjunto de datos]. UCI Machine Learning Repository. https://archive.ics.uci.edu/dataset/336/chronic+kidney+disease
* **Contenido:** 400 pacientes de un hospital de Tamil Nadu (India), 24 atributos clínicos (11 numéricos, 3 ordinales y 10 nominales) y la variable objetivo `class` (250 con ERC y 150 sin ERC).
* **Archivos originales** en `data/raw/`, sin modificar:
  * `chronic_kidney_disease_full.arff`: datos con descripción en el encabezado (el que usan los cuadernos).
  * `chronic_kidney_disease.arff`: los mismos datos sin la descripción.
  * `chronic_kidney_disease.info.txt`: descripción de las variables.
* **Conjunto limpio** en `data/processed/ckd_limpio.csv`. Lo genera la Sumativa 1 y es la entrada de las sumativas 2 y 3.

**Problemas de calidad documentados:**

* Tres filas del ARFF tienen comas sobrantes; los cuadernos las corrigen al leer el archivo.
* Tres valores incompatibles con la vida (sodio de 4,5 mEq/L y potasios de 39 y 47 mEq/L) se marcan como faltantes.
* Solo el 39,5 % de los pacientes tiene todas las variables completas, y los faltantes se concentran en el grupo con ERC.
* El grupo sin ERC está formado por personas sanas: ninguno tiene hipertensión, diabetes ni anemia. Las asociaciones de la muestra son, por lo tanto, más fuertes que las de la población que consulta.

## Estructura del repositorio

```
grupo_8_magister_mcdi501/
├── data/
│   ├── raw/                   archivos originales del UCI, sin modificar
│   └── processed/             ckd_limpio.csv (salida de la Sumativa 1)
├── figuras/
│   ├── formativa1/            figuras de la Formativa 1
│   └── sumativa1/             figuras de la Sumativa 1
├── Formativa 1/
│   ├── Formativa1_CKD.ipynb                       cuaderno del grupo
│   └── Formativa1_GiveMeSomeCredit_Codigo.ipynb   ejemplo del profesor (referencia)
├── Sumativa 1/
│   ├── Sumativa1_CKD.ipynb                        cuaderno del grupo
│   └── Sumativa1_GiveMeSomeCredit_Codigo.ipynb    ejemplo del profesor (referencia)
├── README.md
└── requirements.txt           dependencias con versiones fijas
```

## Cómo ejecutar los cuadernos

Requisitos: Python 3.10 o superior y Git.

```powershell
git clone https://github.com/gcruzstm-gif/grupo_8_magister_mcdi501.git
cd grupo_8_magister_mcdi501
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

En macOS o Linux, el entorno se activa con `source .venv/bin/activate`.

Luego, en VS Code o Jupyter:

1. Abrir el cuaderno de la evaluación.
2. Seleccionar el kernel del entorno `.venv`.
3. Ejecutar *Restart & Run All*.

Los cuadernos encuentran la carpeta `data/` desde cualquier subcarpeta del repositorio. La semilla está fijada en `42`, así que los resultados se reproducen exactamente. Cada cuaderno guarda sus figuras en `figuras/` y la Sumativa 1 regenera `data/processed/ckd_limpio.csv`.

**Importante:** los cuadernos deben quedar **fuera** de la carpeta `.venv`. Python crea dentro de ella un `.gitignore` que excluye todo su contenido, de modo que un archivo guardado ahí no se sube a GitHub.

## Dependencias

Versiones fijas en `requirements.txt`: `numpy`, `pandas`, `scipy`, `matplotlib` e `ipykernel`.
