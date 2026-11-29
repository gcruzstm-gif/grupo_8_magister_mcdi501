"""Funciones de apoyo para las pruebas de hipótesis (sección 4 del notebook)."""
import numpy as np
import pandas as pd
from scipy import stats


def welch(x1, x0):
    """Prueba t de Welch (dos colas) y d de Cohen como tamaño del efecto."""
    x1, x0 = pd.Series(x1).dropna(), pd.Series(x0).dropna()
    t, p = stats.ttest_ind(x1, x0, equal_var=False)
    sp = np.sqrt((x1.var(ddof=1) + x0.var(ddof=1)) / 2)
    return {'n1': len(x1), 'n0': len(x0), 'Media 1': x1.mean(), 'Media 0': x0.mean(),
            'Diferencia': x1.mean() - x0.mean(), 't': t, 'valor p': p, 'd de Cohen': (x1.mean() - x0.mean()) / sp}


def chi_cuadrado(tabla):
    """Chi-cuadrado de independencia, frecuencia esperada mínima y V de Cramér."""
    chi2, p, gl, esperadas = stats.chi2_contingency(tabla)
    v = np.sqrt(chi2 / (tabla.values.sum() * (min(tabla.shape) - 1)))
    return {'Chi-cuadrado': chi2, 'gl': gl, 'valor p': p, 'Esperada mínima': esperadas.min(), 'V de Cramér': v}


def mann_whitney(x1, x0):
    """Mann-Whitney U (dos colas) y correlación biserial de rangos como tamaño del efecto
    (de -1 a 1: proporción de pares en que el grupo 1 supera al 0, menos la inversa)."""
    x1, x0 = pd.Series(x1).dropna(), pd.Series(x0).dropna()
    u, p = stats.mannwhitneyu(x1, x0, alternative='two-sided')
    r = 2 * u / (len(x1) * len(x0)) - 1
    return {'n1': len(x1), 'n0': len(x0), 'Mediana 1': x1.median(), 'Mediana 0': x0.median(),
            'U': u, 'valor p': p, 'r biserial': r}


def spearman_tabla(df, factores, marcadores):
    """Correlación de Spearman con su valor p para cada par factor de riesgo - marcador."""
    filas = []
    for f in factores:
        for m in marcadores:
            par = df[[f, m]].dropna()
            rho, p = stats.spearmanr(par[f], par[m])
            filas.append({'Factor': f, 'Marcador': m, 'n': len(par), 'rho de Spearman': rho, 'valor p': p})
    return pd.DataFrame(filas)
