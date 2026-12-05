"""Funciones de apoyo para la Sumativa 2: bootstrap, permutación, jackknife y simulación.

Todas las funciones reciben la semilla de forma explícita para que cada sección del cuaderno sea
reproducible por separado. Los estadísticos están escritos de forma vectorizada (argumento `axis`) para
que `scipy.stats.bootstrap` y `scipy.stats.permutation_test` los evalúen por lotes.
"""
import numpy as np
import pandas as pd
from scipy import stats

B_DEFECTO = 10_000


# ---------------------------------------------------------------------------
# Estadísticos vectorizados
# ---------------------------------------------------------------------------

def media(x, axis=-1):
    return np.mean(x, axis=axis)


def mediana(x, axis=-1):
    return np.median(x, axis=axis)


def proporcion(x, axis=-1):
    """Proporción de unos en un indicador 0/1."""
    return np.mean(x, axis=axis)


def odds_ratio(x1, x0, axis=-1):
    """Razón de odds de la exposición (indicador 0/1) entre casos (x1) y controles (x0).
    Es la misma OR de S1: (a·d)/(b·c) = [p1/(1-p1)] / [p0/(1-p0)]."""
    p1, p0 = np.mean(x1, axis=axis), np.mean(x0, axis=axis)
    with np.errstate(divide='ignore', invalid='ignore'):
        return (p1 / (1 - p1)) / (p0 / (1 - p0))


def dif_medias(x1, x0, axis=-1):
    return np.mean(x1, axis=axis) - np.mean(x0, axis=axis)


def t_welch(x1, x0, axis=-1):
    """Estadístico t de Welch (diferencia de medias dividida por su error estándar)."""
    n1, n0 = x1.shape[axis], x0.shape[axis]
    v1, v0 = np.var(x1, axis=axis, ddof=1), np.var(x0, axis=axis, ddof=1)
    return dif_medias(x1, x0, axis) / np.sqrt(v1 / n1 + v0 / n0)


def u_mann_whitney(x1, x0, axis=-1):
    """Estadístico U del grupo 1, igual al que entrega scipy en S1."""
    return stats.mannwhitneyu(x1, x0, axis=axis, alternative='two-sided').statistic


def pearson(x, y, axis=-1):
    xc = x - np.mean(x, axis=axis, keepdims=True)
    yc = y - np.mean(y, axis=axis, keepdims=True)
    return np.sum(xc * yc, axis=axis) / np.sqrt(np.sum(xc**2, axis=axis) * np.sum(yc**2, axis=axis))


def spearman(x, y, axis=-1):
    """Spearman = Pearson sobre los rangos (empates con rango promedio), como scipy.stats.spearmanr."""
    return pearson(stats.rankdata(x, axis=axis), stats.rankdata(y, axis=axis), axis=axis)


# ---------------------------------------------------------------------------
# Bootstrap no paramétrico
# ---------------------------------------------------------------------------

def _jackknife_valores(data, estadistico, paired):
    """Valores leave-one-out del estadístico. Con varias muestras independientes se omite una
    observación a la vez de cada muestra (igual que scipy para el BCa)."""
    data = [np.asarray(d) for d in data]
    if paired:
        n = len(data[0])
        return np.array([estadistico(*[np.delete(d, i) for d in data], axis=-1) for i in range(n)])
    vals = []
    for k, d in enumerate(data):
        for i in range(len(d)):
            otros = [np.delete(d, i) if j == k else data[j] for j in range(len(data))]
            vals.append(estadistico(*otros, axis=-1))
    return np.array(vals)


def bootstrap_ic(data, estadistico, B=B_DEFECTO, seed=42, paired=False, conf=0.95):
    """Bootstrap no paramétrico con IC percentil y BCa (Efron, 1987).

    - `data`: tupla de arreglos. Con `paired=False` y dos arreglos, cada muestra se remuestrea por
      separado (bootstrap estratificado: respeta el tamaño fijo de cada grupo, como en el diseño de S1).
    - Las remuestras se generan con `scipy.stats.bootstrap`; los IC percentil y BCa se calculan sobre la
      MISMA distribución bootstrap, de modo que ambos son directamente comparables.
    - BCa: z0 corrige el sesgo (proporción de réplicas bajo la estimación; los empates cuentan la mitad)
      y `a` corrige la asimetría (aceleración, estimada por jackknife). En la mediana de datos con muchos
      empates el jackknife es degenerado (todos los valores leave-one-out son iguales) y `a` no se puede
      estimar: se usa a = 0, es decir, el intervalo BC (solo corrección de sesgo). `scipy` devuelve NaN
      en ese caso; la columna 'a estimable' lo deja registrado.
    """
    data = tuple(np.asarray(d, dtype=float) for d in data)
    theta = float(estadistico(*data, axis=-1))
    res = stats.bootstrap(data, estadistico, n_resamples=B, method='percentile', paired=paired,
                          vectorized=True, confidence_level=conf, rng=np.random.default_rng(seed))
    dist = res.bootstrap_distribution
    alfa = (1 - conf) / 2
    perc = np.percentile(dist, [100 * alfa, 100 * (1 - alfa)])
    # Corrección de sesgo z0
    prop = np.mean(dist < theta) + 0.5 * np.mean(dist == theta)
    z0 = stats.norm.ppf(prop)
    # Aceleración a por jackknife
    jk = _jackknife_valores(data, estadistico, paired)
    d = jk.mean() - jk
    estimable = np.sum(d**2) > 0
    a = np.sum(d**3) / (6 * np.sum(d**2) ** 1.5) if estimable else 0.0
    zl, zu = stats.norm.ppf(alfa), stats.norm.ppf(1 - alfa)
    a1 = stats.norm.cdf(z0 + (z0 + zl) / (1 - a * (z0 + zl)))
    a2 = stats.norm.cdf(z0 + (z0 + zu) / (1 - a * (z0 + zu)))
    bca = np.percentile(dist, [100 * a1, 100 * a2])
    return {'Estimación': theta, 'EE bootstrap': dist.std(ddof=1), 'Sesgo bootstrap': dist.mean() - theta,
            'Perc. inf.': perc[0], 'Perc. sup.': perc[1], 'BCa inf.': bca[0], 'BCa sup.': bca[1],
            'z0': z0, 'a': a, 'a estimable': bool(estimable), 'Valores únicos': len(np.unique(dist)),
            'dist': dist}


# ---------------------------------------------------------------------------
# Test de permutación
# ---------------------------------------------------------------------------

def permutacion(x1, x0, estadistico, B=B_DEFECTO, seed=42):
    """Test de permutación de dos muestras independientes (dos colas) con scipy.stats.permutation_test.
    Bajo H0 las etiquetas de grupo son intercambiables, así que se reasignan al azar B veces.
    El valor p incluye la corrección (conteo + 1) / (B + 1), por lo que nunca es exactamente 0."""
    x1, x0 = np.asarray(x1, float), np.asarray(x0, float)
    res = stats.permutation_test((x1, x0), estadistico, permutation_type='independent',
                                 n_resamples=B, vectorized=True, alternative='two-sided',
                                 rng=np.random.default_rng(seed))
    nula = res.null_distribution
    obs = float(res.statistic)
    return {'Observado': obs, 'p permutación': res.pvalue,
            'Excesos': int(np.sum(np.abs(nula - nula.mean()) >= abs(obs - nula.mean()))),
            'z del observado': (obs - nula.mean()) / nula.std(ddof=1), 'nula': nula}


def chi2_estadistico(tramo, y, axis=-1):
    """Chi-cuadrado de independencia tramo x diagnóstico, vectorizado sobre las permutaciones de y.
    `tramo` son códigos 0..K-1 (fijos) e `y` el indicador ckd (permutado)."""
    tramo = np.asarray(tramo)
    K = int(tramo.max()) + 1
    n = tramo.shape[-1]
    filas = np.array([(tramo == k).sum() for k in range(K)], dtype=float)
    ckd = np.stack([np.sum(y * (tramo == k), axis=axis) for k in range(K)], axis=-1)
    obs = np.stack([ckd, filas - ckd], axis=-1)                      # (..., K, 2)
    col = np.stack([ckd.sum(-1), (filas - ckd).sum(-1)], axis=-1)    # (..., 2)
    esp = filas[:, None] * col[..., None, :] / n
    return np.sum((obs - esp) ** 2 / esp, axis=(-2, -1))


def permutacion_chi2(tramo, y, B=B_DEFECTO, seed=42):
    """Permuta el diagnóstico respecto del tramo etario (prueba de independencia)."""
    tramo, y = np.asarray(tramo), np.asarray(y, float)
    rng = np.random.default_rng(seed)
    obs = float(chi2_estadistico(tramo, y))
    nula = np.empty(B)
    for i0 in range(0, B, 1000):
        lote = np.array([rng.permutation(y) for _ in range(min(1000, B - i0))])
        nula[i0:i0 + len(lote)] = chi2_estadistico(tramo, lote)
    p = (np.sum(nula >= obs) + 1) / (B + 1)
    return {'Observado': obs, 'p permutación': p, 'Excesos': int(np.sum(nula >= obs)),
            'z del observado': (obs - nula.mean()) / nula.std(ddof=1), 'nula': nula}


def permutacion_correlacion(x, y, estadistico=None, B=B_DEFECTO, seed=42):
    """Test de permutación para una correlación: se baraja y respecto de x (rompe la asociación y
    conserva las distribuciones marginales)."""
    estadistico = estadistico or spearman
    x, y = np.asarray(x, float), np.asarray(y, float)
    res = stats.permutation_test((y,), lambda yy, axis=-1: estadistico(x, yy, axis=axis),
                                 permutation_type='pairings', n_resamples=B, vectorized=True,
                                 alternative='two-sided', rng=np.random.default_rng(seed))
    nula = res.null_distribution
    obs = float(res.statistic)
    return {'Observado': obs, 'p permutación': res.pvalue,
            'Excesos': int(np.sum(np.abs(nula) >= abs(obs))),
            'z del observado': (obs - nula.mean()) / nula.std(ddof=1), 'nula': nula}


# ---------------------------------------------------------------------------
# Jackknife
# ---------------------------------------------------------------------------

def jackknife(data, estadistico, paired=True):
    """Error estándar jackknife y valores de influencia de cada observación.
    Influencia_i = (n-1)·(θ̂ - θ̂_(-i)): cuánto cambia el estadístico por la presencia del paciente i."""
    data = tuple(np.asarray(d, dtype=float) for d in data)
    theta = float(estadistico(*data, axis=-1))
    jk = _jackknife_valores(data, estadistico, paired)
    n = len(jk)
    ee = np.sqrt((n - 1) / n * np.sum((jk - jk.mean()) ** 2))
    influencia = (n - 1) * (theta - jk)
    return {'Estimación': theta, 'EE jackknife': ee, 'Sesgo jackknife': (n - 1) * (jk.mean() - theta),
            'Rango leave-one-out': (jk.min(), jk.max()), 'influencia': influencia, 'loo': jk}


# ---------------------------------------------------------------------------
# Utilidades de Monte Carlo
# ---------------------------------------------------------------------------

def media_acumulada(x):
    """Media acumulada y error estándar de Monte Carlo acumulado (para evaluar convergencia)."""
    x = np.asarray(x, float)
    k = np.arange(1, len(x) + 1)
    m = np.cumsum(x) / k
    m2 = np.cumsum(x**2) / k
    sd = np.sqrt(np.maximum(m2 - m**2, 0) * k / np.maximum(k - 1, 1))
    return m, sd / np.sqrt(k)
