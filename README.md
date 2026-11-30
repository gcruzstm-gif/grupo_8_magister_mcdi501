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
│   └── descriptiva.py                   # Módulo con funciones auxiliares para tablas y gráficos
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

## Decisiones Técnicas

* XXXXXXX

## Resumen Hallazgos

* XXXXXXX
