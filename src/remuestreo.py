"""Funciones de remuestreo para la Sumativa 2: bootstrap (percentil y BCa), permutación y jackknife."""
import numpy as np
import pandas as pd
from scipy import stats


def jackknife(x, estadistico):
    """Valores leave-one-out del estadístico (x sin la observación i, para cada i)."""
    x = np.asarray(x)
    return np.array([estadistico(np.delete(x, i)) for i in range(len(x))])


def bootstrap_ic(x, estadistico, estadistico_filas, rng, B=10_000, conf=0.95):
    """Bootstrap no paramétrico con IC percentil y BCa.

    `estadistico` se aplica a un vector; `estadistico_filas` a una matriz de remuestras (una por fila).
    z0 corrige el sesgo (proporción de réplicas bajo el estimador, contando la mitad de los empates) y
    `a` corrige la asimetría (aceleración estimada con jackknife)."""
    x = pd.Series(x).dropna().values
    n, theta = len(x), estadistico(x)
    reps = estadistico_filas(x[rng.integers(0, n, size=(B, n))])
    alfa = 1 - conf
    p_lo, p_hi = np.percentile(reps, [100 * alfa / 2, 100 * (1 - alfa / 2)])
    z0 = stats.norm.ppf(np.mean(reps < theta) + 0.5 * np.mean(reps == theta))
    j = jackknife(x, estadistico)
    d = j.mean() - j
    den = (d ** 2).sum()
    a = (d ** 3).sum() / (6 * den ** 1.5) if den > 0 else 0.0
    z = stats.norm.ppf([alfa / 2, 1 - alfa / 2])
    cuantiles = stats.norm.cdf(z0 + (z0 + z) / (1 - a * (z0 + z)))
    b_lo, b_hi = np.percentile(reps, 100 * cuantiles)
    return {'n': n, 'Estimación': theta, 'Perc. inf.': p_lo, 'Perc. sup.': p_hi, 'BCa inf.': b_lo,
            'BCa sup.': b_hi, 'z0': z0, 'a': a, 'EE bootstrap': reps.std(ddof=1),
            'Valores distintos': len(np.unique(reps)), 'reps': reps}


def permutaciones(etiquetas, rng, B=10_000):
    """Matriz B x n con permutaciones aleatorias de las etiquetas de grupo (booleanas)."""
    etiquetas = np.asarray(etiquetas)
    return np.array([rng.permutation(etiquetas) for _ in range(B)])


def valor_p_permutacion(nula, observado, centro=0.0):
    """Valor p bilateral de permutación con corrección (k + 1) / (B + 1)."""
    nula = np.asarray(nula)
    return (np.sum(np.abs(nula - centro) >= abs(observado - centro)) + 1) / (len(nula) + 1)


def spearman_filas(X, Y):
    """Correlación de Spearman fila a fila (cada fila es una remuestra bootstrap)."""
    rx = stats.rankdata(X, axis=1)
    ry = stats.rankdata(Y, axis=1)
    rx -= rx.mean(axis=1, keepdims=True)
    ry -= ry.mean(axis=1, keepdims=True)
    return (rx * ry).sum(axis=1) / np.sqrt((rx ** 2).sum(axis=1) * (ry ** 2).sum(axis=1))
