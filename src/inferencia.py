"""Funciones de apoyo para estimación por intervalos (sección 3 del notebook)."""
import numpy as np
import pandas as pd
from scipy import stats


def ic_media_t(x, conf=0.95):
    """Media e IC con la distribución t de Student (varianza poblacional desconocida)."""
    x = pd.Series(x).dropna()
    n, m, s = len(x), x.mean(), x.std(ddof=1)
    se = s / np.sqrt(n)
    t = stats.t.ppf(1 - (1 - conf) / 2, df=n - 1)
    return {'n': n, 'Estimación': m, 'EE': se, 'IC inf.': m - t * se, 'IC sup.': m + t * se}


def ic_mediana(x, conf=0.95):
    """Mediana e IC no paramétrico basado en estadísticos de orden.
    El número de observaciones bajo la mediana poblacional sigue una Binomial(n, 0.5), lo que
    permite elegir las posiciones r y n-r+1 de los datos ordenados sin suponer normalidad."""
    x = np.sort(pd.Series(x).dropna().values)
    n = len(x)
    r = max(int(stats.binom.ppf((1 - conf) / 2, n, 0.5)), 1)
    return {'n': n, 'Estimación': np.median(x), 'EE': np.nan, 'IC inf.': x[r - 1], 'IC sup.': x[n - r]}


def ic_proporcion(k, n, conf=0.95):
    """Proporción con IC de Wald (aproximación normal) y, como verificación, el de Wilson."""
    z = stats.norm.ppf(1 - (1 - conf) / 2)
    p = k / n
    se = np.sqrt(p * (1 - p) / n)
    centro = (p + z**2 / (2 * n)) / (1 + z**2 / n)
    margen = z * np.sqrt(p * (1 - p) / n + z**2 / (4 * n**2)) / (1 + z**2 / n)
    return {'n': n, 'Estimación': p, 'EE': se, 'IC inf.': p - z * se, 'IC sup.': p + z * se,
            'Wilson inf.': centro - margen, 'Wilson sup.': centro + margen}


def tabla_ic(df, columnas, funcion, etiquetas=None):
    """Aplica una función de IC a varias columnas y devuelve una tabla."""
    filas = {(etiquetas or {}).get(c, c): funcion(df[c]) for c in columnas}
    return pd.DataFrame(filas).T
