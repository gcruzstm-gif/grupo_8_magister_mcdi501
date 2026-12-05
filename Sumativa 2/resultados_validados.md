# Resultados validados de la Sumativa 2 (entrada para la Sumativa 3)

Proyecto: factores de riesgo para la detección temprana de la enfermedad renal crónica (ERC).
Generado automáticamente por `Sumativa 2/Sumativa2_CKD_Codigo.ipynb` (semilla 42, 10,000 remuestras/permutaciones/iteraciones).

## 1. Tabla de resultados validados

| Tipo | Resultado S1 | Valor S1 | IC 95% S1 | IC 95% S2 (BCa) | Evidencia S2 | Veredicto |
| --- | --- | --- | --- | --- | --- | --- |
| Parámetro | Edad media (años) | 51.483 | [49.78; 53.19] | [49.76; 53.14] | percentil [49.77; 53.16]; z0=0.00, a=-0.006 | Robusto |
| Parámetro | Mediana glucosa (mg/dl) | 121.000 | [117.00; 125.00] | [117.00; 125.00] | percentil [117.00; 125.00]; z0=-0.01, a=0.000 | Robusto |
| Parámetro | Mediana presión (mm/Hg) | 80.000 | [70.00; 80.00] | [70.00; 80.00] | percentil [70.00; 80.00]; z0=0.37, a=0.000 | Robusto, pero poco informativo (valores en múltiplos de 10) |
| Parámetro | Mediana creatinina (mg/dl) | 1.300 | [1.20; 1.50] | [1.20; 1.60] | percentil [1.20; 1.50]; z0=0.30, a=0.009 | Robusto (BCa se mueve un paso de la escala discreta) |
| Parámetro | Mediana urea (mg/dl) | 42.000 | [39.00; 46.00] | [39.00; 46.00] | percentil [39.00; 46.00]; z0=0.11, a=0.000 | Robusto |
| Parámetro | Proporción ckd | 0.625 | [0.58; 0.67] | [0.58; 0.67] | percentil [0.58; 0.67]; z0=-0.01, a=-0.004 | Robusto |
| Parámetro | OR tramo 60+ | 3.345 | [2.11; 5.31] | [2.12; 5.36] | percentil [2.16; 5.47]; z0=-0.01, a=-0.011 | Robusto |
| Parámetro | Media creatinina (mg/dl) [no usada en S1] | 2.882 |  |  | cae 45% sin atípicos; un paciente la mueve 4.1% | No robusta: confirma la Decisión 5 de S1 (usar mediana) |
| Prueba | Welch: edad (t) | p=3.4e-06 |  |  | p perm.=2.0e-04 (10,000 perm.); observado a 4.7 DE de la nula | Robusto |
| Prueba | Chi-cuadrado: tramo etario | p=4.9e-08 |  |  | p perm.=1.0e-04 (10,000 perm.); observado a 15.8 DE de la nula | Robusto |
| Prueba | Mann-Whitney: glucosa (U) | p=2.3e-15 |  |  | p perm.=2.0e-04 (10,000 perm.); observado a 8.1 DE de la nula | Robusto |
| Prueba | Mann-Whitney: presión (U) | p=1.6e-08 |  |  | p perm.=2.0e-04 (10,000 perm.); observado a 5.7 DE de la nula | Robusto |
| Prueba | Spearman: presión vs urea | p=3.8e-04 |  |  | p perm.=1.0e-03 (10,000 perm.); observado a 3.5 DE de la nula; con 100,000 perm. p=4.6e-04 | Robusto |
| Correlación | Spearman Edad vs creatinina | 0.349 |  | [0.25; 0.44] | sin atípicos 0.40; dentro de ckd 0.19 [0.05; 0.33] | Robusta |
| Correlación | Spearman Glucosa vs creatinina | 0.359 |  | [0.26; 0.45] | sin atípicos 0.36; dentro de ckd 0.00 [-0.14; 0.14] | Cautela: desaparece dentro de ckd (la produce la mezcla de grupos) |
| Correlación | Spearman Presión vs creatinina | 0.301 |  | [0.20; 0.39] | sin atípicos 0.19; dentro de ckd 0.15 [0.03; 0.28] | Cautela: cambia -38% sin atípicos |
| Correlación | Spearman Glucosa vs urea | 0.195 |  | [0.09; 0.29] | sin atípicos 0.13; dentro de ckd 0.00 [-0.13; 0.14] | Cautela: imprecisa (CV=0.27); cambia -31% sin atípicos; desaparece dentro de ckd (la produce la mezcla de grupos) |
| Correlación | Spearman Presión vs urea | 0.184 |  | [0.08; 0.28] | sin atípicos 0.09; dentro de ckd 0.13 [0.00; 0.26] | Cautela: imprecisa (CV=0.28); cambia -53% sin atípicos y su IC incluye 0 |

## 2. Parámetros robustamente estimados

- Los 7 IC clásicos de S1 coinciden con los bootstrap percentil y BCa (anchos entre 0,97 y 1,33 veces el clásico; el único desplazamiento es un paso de la escala discreta en la mediana de creatinina).
- Por grupo de diagnóstico, los IC de edad, glucosa, creatinina y urea siguen separados con los tres métodos; la presión arterial sigue sin separarse por estar registrada en múltiplos de 10 mm/Hg.
- OR del tramo 60+ = 3.35, IC bootstrap BCa [2.12; 5.36]; la simulación confirma que no depende de la composición de la muestra y que el IC de Woolf cubre al 95.1%.

## 3. Correlaciones

- Robustas en las tres pruebas (bootstrap total, sin atípicos y dentro de ckd): Edad vs creatinina.
- Presentes dentro de ckd, pero con magnitud sensible a los atípicos: Presión vs creatinina, Presión vs urea.
- Producidas por la mezcla de enfermos y controles (desaparecen dentro de ckd): Glucosa vs creatinina, Glucosa vs urea.
- Pearson no es confiable con estos datos: con la glucosa y la creatinina pasa de 0.11 a 0.34 al quitar los atípicos.

## 4. Observaciones influyentes

Índice de fila en `data/processed/ckd_limpio.csv` (todas del grupo ckd, con creatinina extrema). Los pacientes 6 y 148 combinan creatinina muy alta con urea casi normal, una combinación clínicamente poco plausible: conviene revisarlos como posibles errores de captura, como el registro desplazado que se corrigió en S1.

| index | edad | glucosa_sangre | creatinina | urea | diagnostico |
| --- | --- | --- | --- | --- | --- |
| 6 | 68.0 | 100.0 | 24.0 | 54.0 | ckd |
| 61 | 67.0 | 182.0 | 32.0 | 391.0 | ckd |
| 84 | 59.0 | 76.0 | 15.0 | 186.0 | ckd |
| 143 | 41.0 | 210.0 | 18.0 | 165.0 | ckd |
| 148 | 69.0 | 171.0 | 48.1 | 26.0 | ckd |
| 153 | 55.0 | 273.0 | 14.2 | 235.0 | ckd |
| 154 | 56.0 | 242.0 | 16.4 | 132.0 | ckd |
| 193 | 32.0 | nan | 18.1 | 223.0 | ckd |

## 5. Simulación de la regla de priorización (60 años o más)

- Con prevalencia de 10%: VPP 19.9% (IC 95% simulado 13.4% a 28.2%), 2.0 veces mejor que examinar al azar, 5.2 exámenes por caso detectado, y solo capta al 49% de los enfermos.
- La entrada más influyente es la prevalencia (25 pp de rango), seguida de la tasa de falsos positivos (10 pp).

## 6. Recomendaciones metodológicas para la Sumativa 3

1. Usar mediana/RIC y Spearman (o transformación log) para creatinina, urea y glucosa; no usar la media de creatinina ni Pearson.
2. Modelar con la OR (regresión logística), que no depende de la composición 250/150; no reportar porcentajes de ckd por categoría como riesgos.
3. Incluir edad, presión y glucosa juntas y controlar por el diagnóstico/edad: la correlación glucosa-creatinina no existe dentro de cada grupo.
4. Combinar la edad con otros factores: la regla 60+ sola deja fuera a cerca de la mitad de los enfermos.
5. Evaluar el modelo con validación cruzada o bootstrap (no solo con la muestra de ajuste) y calibrar las probabilidades a la prevalencia real.
6. Analizar la sensibilidad a los pacientes influyentes listados arriba y a la imputación de faltantes (concentrados en ckd), comparando casos completos e imputación múltiple.
7. La especificidad de la regla está probablemente sobreestimada (controles seleccionados por estar sanos): validar con datos externos.
