"""Funciones de apoyo para la Sumativa 2: bootstrap, BCa, jackknife y tests de permutación.

Todas reciben un generador `rng = np.random.default_rng(semilla)` como argumento, de modo que cada
sección del cuaderno controla su propia aleatoriedad y es reproducible por separado.
"""
import numpy as np
from scipy import stats


# ---------------------------------------------------------------------------------------------
# Bootstrap estratificado
# ---------------------------------------------------------------------------------------------
def bootstrap_estratificado(grupos, estadistico, B, rng):
    """Remuestrea con reemplazo DENTRO de cada grupo y devuelve B réplicas del estadístico.

    grupos      : lista de arreglos 1D (por ejemplo [valores_ckd, valores_notckd]).
    estadistico : función vectorizada que recibe un arreglo 2D (B, n_g) por grupo y devuelve B valores.
    Remuestrear por grupo conserva el tamaño de cada grupo (250 casos y 150 controles en el diseño
    original), que es lo que corresponde en un diseño de casos y controles.
    """
    remuestras = [g[rng.integers(0, len(g), size=(B, len(g)))] for g in grupos]
    return estadistico(*remuestras)


def jackknife(grupos, estadistico):
    """Valores leave-one-out del estadístico (se quita una observación a la vez, en su grupo)."""
    valores = []
    for k, g in enumerate(grupos):
        for i in range(len(g)):
            args = [np.delete(gg, i)[None, :] if j == k else gg[None, :] for j, gg in enumerate(grupos)]
            valores.append(estadistico(*args)[0])
    return np.array(valores)


def ic_percentil(replicas, conf=0.95):
    """IC bootstrap por el método percentil."""
    alfa = 1 - conf
    return tuple(np.percentile(replicas, [100 * alfa / 2, 100 * (1 - alfa / 2)]))


def ic_bca(replicas, estimacion, valores_jack, conf=0.95):
    """IC bootstrap BCa (Efron, 1987).

    z0 corrige el sesgo: mide qué fracción de las réplicas queda bajo la estimación original. Con
    estadísticos discretos (como la mediana de valores redondeados) muchas réplicas EMPATAN con la
    estimación, por lo que los empates se cuentan como media unidad.
    a (aceleración) corrige la asimetría y se estima con jackknife. Si el jackknife no varía
    (ocurre con la mediana), a no se puede estimar y se fija en 0 (el intervalo queda como BC).
    """
    alfa = 1 - conf
    prop = (np.sum(replicas < estimacion) + 0.5 * np.sum(replicas == estimacion)) / len(replicas)
    z0 = stats.norm.ppf(prop)
    d = valores_jack.mean() - valores_jack
    den = (d ** 2).sum()
    a = 0.0 if den == 0 else (d ** 3).sum() / (6 * den ** 1.5)
    z = stats.norm.ppf([alfa / 2, 1 - alfa / 2])
    q = stats.norm.cdf(z0 + (z0 + z) / (1 - a * (z0 + z)))
    lo, hi = np.quantile(replicas, q)
    return lo, hi, z0, a


# Estadísticos vectorizados (reciben arreglos 2D, una fila por réplica)
def media_conjunta(*g):
    return np.concatenate(g, axis=1).mean(axis=1)


def mediana_conjunta(*g):
    return np.median(np.concatenate(g, axis=1), axis=1)


def razon_odds(expuestos_casos, expuestos_controles):
    """OR = odds de exposición en casos / odds de exposición en controles.
    Recibe indicadores 0/1 de exposición (por ejemplo, tener 60 años o más). Si alguna celda queda en
    0 se aplica la corrección de Haldane-Anscombe (+0,5 a las cuatro celdas)."""
    a = expuestos_casos.sum(axis=1); c = expuestos_casos.shape[1] - a
    b = expuestos_controles.sum(axis=1); d = expuestos_controles.shape[1] - b
    cero = (a == 0) | (b == 0) | (c == 0) | (d == 0)
    k = 0.5 * cero
    return ((a + k) * (d + k)) / ((b + k) * (c + k))


def spearman_bootstrap(x, y, B, rng):
    """Réplicas bootstrap de la correlación de Spearman, remuestreando pares (filas) completos."""
    n = len(x)
    idx = rng.integers(0, n, size=(B, n))
    rx = stats.rankdata(x[idx], axis=1); ry = stats.rankdata(y[idx], axis=1)
    rx -= rx.mean(axis=1, keepdims=True); ry -= ry.mean(axis=1, keepdims=True)
    return (rx * ry).sum(axis=1) / np.sqrt((rx ** 2).sum(axis=1) * (ry ** 2).sum(axis=1))


# ---------------------------------------------------------------------------------------------
# Test de permutación
# ---------------------------------------------------------------------------------------------
def test_permutacion(x1, x0, estadistico, B, rng):
    """Test de permutación bilateral para dos grupos independientes.

    Bajo H0 las etiquetas de grupo son intercambiables: se mezclan B veces y se recalcula el
    estadístico. El valor p cuenta cuántas permutaciones son al menos tan extremas como el valor
    observado; se suma 1 arriba y abajo para incluir la propia muestra observada (así p nunca es 0).
    """
    z = np.concatenate([x1, x0]); n1 = len(x1)
    obs = estadistico(x1, x0)
    nula = np.empty(B)
    for b in range(B):
        p = rng.permutation(z)
        nula[b] = estadistico(p[:n1], p[n1:])
    extremos = int(np.sum(np.abs(nula) >= abs(obs) - 1e-12))
    valor_p = (extremos + 1) / (B + 1)
    return obs, nula, valor_p, extremos


def dif_medias(a, b):
    return np.mean(a) - np.mean(b)


def dif_medianas(a, b):
    return np.median(a) - np.median(b)


def u_centrado(a, b):
    """Estadístico U de Mann-Whitney centrado en su valor esperado bajo H0 (n1*n0/2)."""
    r = stats.rankdata(np.concatenate([a, b]))
    u = r[:len(a)].sum() - len(a) * (len(a) + 1) / 2
    return u - len(a) * len(b) / 2
