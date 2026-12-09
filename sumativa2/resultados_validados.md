# Resultados validados de la Sumativa 2 (entrada para la Sumativa 3)

Proyecto: factores de riesgo para la detección temprana de la enfermedad renal crónica (ERC).  
Generado por `Sumativa2_CKD_Codigo.ipynb` (sección 6) con semilla 42 y B = 10,000 remuestras / permutaciones / iteraciones. La misma tabla está en `resultados_validados.csv`.

## 1. Síntesis

- **Robusto:** las diferencias entre `ckd` y `notckd` en edad, glucosa y presión (permutación, sin atípicos, jackknife), la asociación tramo etario × diagnóstico (χ² por permutación) con su OR de 60+ (3.35; IC BCa [2.12; 5.40]), los IC por grupo de edad (media) y de glucosa, urea y creatinina (mediana), y las proporciones de hipertensión y diabetes en `ckd`.
- **Cautela:** la mediana de la presión (baja resolución por registrarse de 10 en 10), las correlaciones con la urea (dependen de pacientes extremos) y, en general, las correlaciones de la muestra total, que reflejan sobre todo la diferencia entre grupos: dentro de `ckd` solo persisten edad–creatinina y presión–creatinina, débiles.
- **Decisión:** la regla "60 años o más" sirve para priorizar (duplica el rendimiento del tamizaje), pero pierde a cerca de la mitad de los enfermos; el modelo de S3 debe combinar factores. Su rendimiento depende sobre todo de la frecuencia de ERC en la población y, entre los parámetros de S1, de p0 (estimado con los controles).

## 2. Parámetros robustamente estimados (IC por grupo, proporciones y OR)

| Resultado S1 | Grupo | n | Valor S1 | IC 95% S1 | IC 95% S2 | Evidencia S2 | Veredicto | Uso en S3 |
|---|---|---|---|---|---|---|---|---|
| Media Edad (años) | ckd | 242 | 54.541 | [52.34; 56.74] | percentil [52.26; 56.66]; BCa [52.18; 56.61] | z0 = -0.011; a = -0.0125; 0.2% remuestras = estimación | Robusto | Usar media (IC t) |
| Media Edad (años) | notckd | 149 | 46.517 | [43.99; 49.05] | percentil [44.08; 48.95]; BCa [44.04; 48.92] | z0 = -0.018; a = 0.0010; 0.2% remuestras = estimación | Robusto | Usar media (IC t) |
| Mediana Presión (mmHg) | ckd | 240 | 80.0 | [70.00; 80.00] | percentil [75.00; 80.00]; BCa [80.00; 80.00] | z0 = 0.037; a = 0.0000; 97.1% remuestras = estimación | Cautela: BCa colapsa a ancho cero por empates; usar IC percentil | Tratar la presión como ordinal o con rangos |
| Mediana Presión (mmHg) | notckd | 148 | 70.0 | [70.00; 80.00] | percentil [70.00; 80.00]; BCa [70.00; 80.00] | z0 = -0.099; a = 0.0000; 92.1% remuestras = estimación | Cautela: baja resolución por empates (92% de remuestras iguales); usar IC percentil | Tratar la presión como ordinal o con rangos |
| Mediana Glucosa (mg/dl) | ckd | 212 | 143.5 | [130.00; 160.00] | percentil [130.00; 159.50]; BCa [130.50; 160.00] | z0 = 0.018; a = 0.0000; 2.7% remuestras = estimación | Robusto | Usar mediana |
| Mediana Glucosa (mg/dl) | notckd | 144 | 107.5 | [102.00; 113.00] | percentil [102.00; 113.00]; BCa [102.00; 113.00] | z0 = -0.020; a = 0.0000; 4.2% remuestras = estimación | Robusto | Usar mediana |
| Mediana Creatinina (mg/dl) | ckd | 237 | 2.2 | [2.00; 2.70] | percentil [2.00; 2.70]; BCa [1.90; 2.50] | z0 = -0.467; a = 0.0001; 42.4% remuestras = estimación | Robusto (BCa corre un paso por empates; no se superpone con notckd) | Usar mediana; la media depende de la fila 148 |
| Mediana Creatinina (mg/dl) | notckd | 145 | 0.9 | [0.80; 1.00] | percentil [0.80; 1.00]; BCa [0.80; 1.00] | z0 = 0.176; a = 0.0138; 78.0% remuestras = estimación | Robusto | Usar mediana |
| Mediana Urea (mg/dl) | ckd | 237 | 53.0 | [48.00; 60.00] | percentil [49.00; 60.00]; BCa [49.00; 60.00] | z0 = -0.011; a = 0.0000; 25.1% remuestras = estimación | Robusto | Usar mediana |
| Mediana Urea (mg/dl) | notckd | 144 | 33.0 | [29.00; 37.00] | percentil [29.00; 37.00]; BCa [29.50; 38.00] | z0 = 0.150; a = 0.0000; 20.0% remuestras = estimación | Robusto | Usar mediana |
| Proporción: Hipertensión en ckd | ckd | 250 | 0.588 | Wald [0.527; 0.649]; Wilson [0.526; 0.647] | percentil [0.528; 0.648]; BCa [0.528; 0.648] | z0 = -0.011; a = -0.0038; EE Wald 0.0311 vs bootstrap 0.0306 | Robusto | Antecedente candidato del modelo (combinar con la edad) |
| Proporción: Diabetes en ckd | ckd | 250 | 0.548 | Wald [0.486; 0.610]; Wilson [0.486; 0.609] | percentil [0.488; 0.608]; BCa [0.488; 0.608] | z0 = 0.013; a = -0.0020; EE Wald 0.0315 vs bootstrap 0.0309 | Robusto | Antecedente candidato del modelo (combinar con la edad) |
| OR edad 60+ vs <60 (ckd vs notckd) | ckd vs notckd | 391 | 3.345 | Woolf [2.11; 5.31] | percentil [2.16; 5.57]; BCa [2.12; 5.40] | bootstrap estratificado (10,000 remuestras); z0 = -0.017; a = -0.0110; 100.00% remuestras OR > 1 | Robusto (los tres IC excluyen 1) | Insumo de la regla 60+; reportar con IC bootstrap (asimétrico) |

## 3. Pruebas de hipótesis validadas

| Resultado S1 | Grupo | n | Valor S1 | IC 95% S1 | IC 95% S2 | Evidencia S2 | Veredicto | Uso en S3 |
|---|---|---|---|---|---|---|---|---|
| t de Welch: Edad: diferencia de medias (años) | ckd vs notckd | 391 | p = 3.4e-06 |  |  | p permutación = 0.0001 (10,000 perm.; 0 tan extremas); sin atípicos p = 7.3e-10 (n = 381) | Robusto | Variable candidata del modelo de detección |
| Mann-Whitney: Glucosa: U de Mann-Whitney | ckd vs notckd | 356 | p = 2.3e-15 |  |  | p permutación = 0.0001 (10,000 perm.; 0 tan extremas); sin atípicos p = 8.2e-10 (n = 322) | Robusto | Variable candidata del modelo de detección |
| Mann-Whitney: Presión: U de Mann-Whitney | ckd vs notckd | 388 | p = 1.6e-08 |  |  | p permutación = 0.0001 (10,000 perm.; 0 tan extremas); sin atípicos p = 1.2e-05 (n = 352) | Robusto | Variable candidata del modelo de detección |
| Chi-cuadrado: tramo etario × diagnóstico | ckd vs notckd | 391 | chi2(2) = 33.68; p = 4.9e-08 |  |  | p permutación = 0.0001 (10,000 perm.; 0 tan extremas); percentil 95 nula 6.08 vs chi2(2) 5.99 | Robusto | Respalda usar la edad (tramo 60+) como criterio de priorización |

## 4. Estabilidad de correlaciones (Spearman)

| Resultado S1 | Grupo | n | Valor S1 | IC 95% S1 | IC 95% S2 | Evidencia S2 | Veredicto | Uso en S3 |
|---|---|---|---|---|---|---|---|---|
| Spearman Edad – creatinina | total | 373 | 0.349 |  | [0.254; 0.443] | EE jackknife 0.048; sin atípicos rho = 0.396 (p = 1.6e-13); ckd 0.19 [+0.05; +0.32]; notckd 0.01 [-0.15; +0.18] | Estable (persiste sin atípicos y dentro de ckd) | Ajustar por diagnóstico |
| Spearman Presión – creatinina | total | 372 | 0.301 |  | [0.202; 0.392] | EE jackknife 0.047; sin atípicos rho = 0.188 (p = 1.2e-03); ckd 0.15 [+0.02; +0.28]; notckd 0.09 [-0.08; +0.25] | Estable en signo; magnitud sensible a atípicos (-38%); persiste débil dentro de ckd | Ajustar por diagnóstico |
| Spearman Glucosa – creatinina | total | 351 | 0.359 |  | [0.262; 0.452] | EE jackknife 0.049; sin atípicos rho = 0.356 (p = 1.2e-09); ckd 0.00 [-0.14; +0.14]; notckd 0.15 [-0.02; +0.31] | Cautela: desaparece dentro de cada grupo (la produce la diferencia entre grupos) | Ajustar por diagnóstico |
| Spearman Presión – urea | total | 371 | 0.184 |  | [0.082; 0.282] | EE jackknife 0.052; sin atípicos rho = 0.086 (p = 1.3e-01); ckd 0.13 [-0.00; +0.26]; notckd -0.08 [-0.25; +0.10] | Cautela: depende de pacientes extremos y desaparece dentro de cada grupo | Ajustar por diagnóstico; preferir creatinina a urea |
| Spearman Glucosa – urea | total | 351 | 0.195 |  | [0.091; 0.296] | EE jackknife 0.052; sin atípicos rho = 0.135 (p = 2.2e-02); ckd 0.00 [-0.13; +0.14]; notckd -0.08 [-0.26; +0.10] | Cautela: depende de pacientes extremos y desaparece dentro de cada grupo | Ajustar por diagnóstico; preferir creatinina a urea |

## 5. Regla de priorización "60 años o más" (Monte Carlo)

| Resultado S1 | Grupo | n | Valor S1 | IC 95% S1 | IC 95% S2 | Evidencia S2 | Veredicto | Uso en S3 |
|---|---|---|---|---|---|---|---|---|
| Regla 60+ (OR = 3,35): VPP | Muestra S1 (62,5%) | 1000 | 0.786 |  | [0.716; 0.852] | VPP simulado 0.786; exámenes por caso 1.3 vs 1.6 sin regla; ganancia 1.26; no detectados 51.3% | Útil para priorizar; insuficiente como criterio único | Evaluar el modelo con VPP bajo prevalencias realistas |
| Regla 60+ (OR = 3,35): VPP | Alto riesgo (30%) | 1000 | 0.485 |  | [0.392; 0.596] | VPP simulado 0.487; exámenes por caso 2.1 vs 3.3 sin regla; ganancia 1.62; no detectados 51.3% | Útil para priorizar; insuficiente como criterio único | Evaluar el modelo con VPP bajo prevalencias realistas |
| Regla 60+ (OR = 3,35): VPP | Población general (13%) | 1000 | 0.248 |  | [0.177; 0.344] | VPP simulado 0.250; exámenes por caso 4.1 vs 7.7 sin regla; ganancia 1.93; no detectados 51.2% | Útil para priorizar; insuficiente como criterio único | Evaluar el modelo con VPP bajo prevalencias realistas |
| Regla 60+ (OR = 3,35): VPP | Bajo riesgo (5%) | 1000 | 0.104 |  | [0.060; 0.163] | VPP simulado 0.106; exámenes por caso 9.7 vs 20.0 sin regla; ganancia 2.11; no detectados 51.4% | Útil para priorizar; insuficiente como criterio único | Evaluar el modelo con VPP bajo prevalencias realistas |
| Sensibilidad del VPP a p1 = P(60+ \| ERC)  [IC 95% S1] | Población general (13%) |  | 0.248 |  | [0.223; 0.271] | VPP base 24.8%; rango 4.8 pp al mover solo esta entrada | Entrada de baja influencia | Sin acción: el resultado es poco sensible a p1 |
| Sensibilidad del VPP a p0 = P(60+ \| sin ERC)  [IC 95% S1] | Población general (13%) |  | 0.248 |  | [0.202; 0.320] | VPP base 24.8%; rango 11.8 pp al mover solo esta entrada | Entrada de influencia moderada | Mejorar p0 con controles no seleccionados |
| Sensibilidad del VPP a % de enfermos π  [5% a 30%] | Población general (13%) |  | 0.248 |  | [0.104; 0.485] | VPP base 24.8%; rango 38.2 pp al mover solo esta entrada | Entrada más influyente | Conocer la frecuencia de ERC en la población de aplicación |

## 6. Faltantes y colinealidad (insumos para S3)

| Resultado S1 | Grupo | n | Valor S1 | IC 95% S1 | IC 95% S2 | Evidencia S2 | Veredicto | Uso en S3 |
|---|---|---|---|---|---|---|---|---|
| Faltantes: eritrocitos | ckd vs notckd |  |  |  |  | 49.6% faltante en ckd vs 4.7% en notckd (10.6 veces) | Faltantes no aleatorios (concentrados en enfermos) | Imputación múltiple dentro del entrenamiento + indicador de faltante; candidata a excluir |
| Faltantes: leucocitos | ckd vs notckd |  |  |  |  | 39.6% faltante en ckd vs 4.7% en notckd (8.5 veces) | Faltantes no aleatorios (concentrados en enfermos) | Imputación múltiple dentro del entrenamiento + indicador de faltante |
| Faltantes: potasio | ckd vs notckd |  |  |  |  | 34.0% faltante en ckd vs 3.3% en notckd (10.2 veces) | Faltantes no aleatorios (concentrados en enfermos) | Imputación múltiple dentro del entrenamiento + indicador de faltante |
| Faltantes: sodio | ckd vs notckd |  |  |  |  | 33.2% faltante en ckd vs 3.3% en notckd (10.0 veces) | Faltantes no aleatorios (concentrados en enfermos) | Imputación múltiple dentro del entrenamiento + indicador de faltante |
| Faltantes: hematocrito | ckd vs notckd |  |  |  |  | 26.8% faltante en ckd vs 2.7% en notckd (10.0 veces) | Faltantes no aleatorios (concentrados en enfermos) | Imputación múltiple dentro del entrenamiento + indicador de faltante |
| Faltantes: hemoglobina | ckd vs notckd |  |  |  |  | 18.4% faltante en ckd vs 4.0% en notckd (4.6 veces) | Faltantes no aleatorios (concentrados en enfermos) | Imputación múltiple dentro del entrenamiento + indicador de faltante |
| Faltantes: glucosa_sangre | ckd vs notckd |  |  |  |  | 15.2% faltante en ckd vs 4.0% en notckd (3.8 veces) | Faltantes no aleatorios (concentrados en enfermos) | Imputación múltiple dentro del entrenamiento + indicador de faltante |
| VIF: hemoglobina | total | 264 |  |  |  | VIF = 5.04 | Colinealidad en el límite (VIF ≈ 5) | Usar un solo marcador (hemoglobina) y recalcular el VIF con el modelo completo |
| VIF: hematocrito | total | 264 |  |  |  | VIF = 4.96 | Colinealidad en el límite (VIF ≈ 5) | Usar un solo marcador (hemoglobina) y recalcular el VIF con el modelo completo |
| VIF: eritrocitos | total | 264 |  |  |  | VIF = 3.05 | Colinealidad moderada | Usar un solo marcador (hemoglobina) y recalcular el VIF con el modelo completo |

## 7. Observaciones influyentes

| Resultado S1 | Grupo | n | Valor S1 | IC 95% S1 | IC 95% S2 | Evidencia S2 | Veredicto | Uso en S3 |
|---|---|---|---|---|---|---|---|---|
| Fila 148 | ckd | 1 | creatinina 48.1; urea 26.0 |  |  | Más influyente sobre la media de creatinina ckd (4,11 -> 3,93 mg/dl); la mediana no cambia | Probable error de registro (no se modifica) | Análisis de sensibilidad con y sin la fila |
| Fila 6 | ckd | 1 | creatinina 24.0; urea 54.0 |  |  | Creatinina 24 mg/dl con urea desproporcionadamente baja: mismo patrón, revisar | Sospechosa: revisar con el mismo criterio (no se modifica) | Análisis de sensibilidad con y sin la fila |

## 8. Recomendaciones metodológicas para la Sumativa 3

1. Mantener los datos limpios de S1 sin cambios y reportar los resultados que dependan de la creatinina **con y sin las filas 148 y 6** como análisis de sensibilidad.
2. Usar medianas y métodos basados en rangos para creatinina, urea, glucosa y presión; si el modelo requiere variables continuas, transformar creatinina y urea (por ejemplo, logaritmo).
3. Incluir el diagnóstico (o ajustar por él) al interpretar asociaciones entre variables: las correlaciones de la muestra total exageran las relaciones dentro de cada grupo.
4. Construir un modelo que combine edad, presión, glucosa, hipertensión y diabetes, y evaluarlo con su VPP bajo prevalencias realistas (13% o menos), no solo con la de la muestra (62,5%).
5. Tratar la presión, registrada de 10 en 10 mmHg, como variable ordinal o con métodos de rangos.
6. Mantener las limitaciones de S1 (datos transversales, un solo hospital, controles seleccionados, faltantes concentrados en enfermos), que ningún remuestreo corrige.
7. Faltantes concentrados en los enfermos (eritrocitos 50%, leucocitos 40%, potasio y sodio 33%, frente a menos de 5% en controles): no son aleatorios. Usar imputación múltiple (MICE) dentro de cada partición de entrenamiento, con indicadores de faltante como variables, y comparar con el análisis de casos completos.
8. Colinealidad entre marcadores de glóbulos rojos (VIF preliminar: hemoglobina 5,04, hematocrito 4,96, eritrocitos 3,05): incluir un solo marcador (hemoglobina, la de menos faltantes) y recalcular el VIF con el modelo completo.
