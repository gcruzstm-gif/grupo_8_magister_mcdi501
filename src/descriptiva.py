"""Funciones de apoyo para el análisis descriptivo (sección 2 del notebook)."""
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# Paleta del informe
TEAL, BRICK, OCHRE, INK = '#2f6b76', '#a4503e', '#c0852f', '#2b2b2b'
COLOR_CLASE = {'ckd': BRICK, 'notckd': TEAL}


def tabla_numerica(df, cols):
    """Medidas de tendencia central, dispersión y forma (asimetría y curtosis) para variables numéricas.
    Cada estadístico usa los casos disponibles de esa variable (opción A).
    La curtosis se informa en exceso: vale 0 en una distribución normal."""
    filas = []
    for c in cols:
        x = df[c].dropna()
        q1, q3 = x.quantile([0.25, 0.75])
        filas.append({'Variable': c, 'n': len(x), 'Media': x.mean(), 'Mediana': x.median(),
                      'DE': x.std(ddof=1), 'RIC': q3 - q1, 'CV (%)': x.std(ddof=1) / x.mean() * 100,
                      'Mín': x.min(), 'Máx': x.max(), 'Asimetría': x.skew(),
                      'Curtosis': x.kurt()})
    return pd.DataFrame(filas).set_index('Variable')


def resumen_segun_asimetria(desc, umbral=1.0):
    """Elige la medida de centro y dispersión a reportar según la asimetría (Decisión 5):
    |asimetría| > umbral -> mediana y RIC; en otro caso -> media y DE."""
    asim = desc['Asimetría'].abs() > umbral
    out = pd.DataFrame({
        'n': desc['n'],
        'Asimetría': desc['Asimetría'],
        'Medida': np.where(asim, 'Mediana (RIC)', 'Media (DE)'),
        'Centro': np.where(asim, desc['Mediana'], desc['Media']),
        'Dispersión': np.where(asim, desc['RIC'], desc['DE']),
    }, index=desc.index)
    return out


def tabla_categorica(df, cols):
    """Moda, frecuencia de la moda y número de niveles; mediana solo para ordinales."""
    filas = []
    for c in cols:
        s = df[c].dropna()
        fila = {'Variable': c, 'n': len(s), 'Niveles': s.nunique(),
                'Moda': s.mode()[0], '% moda': (s == s.mode()[0]).mean() * 100}
        if isinstance(s.dtype, pd.CategoricalDtype) and s.cat.ordered:
            codigos = s.cat.codes
            fila['Mediana'] = s.cat.categories[int(np.median(codigos))]
        else:
            fila['Mediana'] = '—'
        filas.append(fila)
    return pd.DataFrame(filas).set_index('Variable')


def outliers_iqr(df, cols, k=1.5):
    """Cuenta valores fuera de [Q1 - k*RIC, Q3 + k*RIC] por variable."""
    filas = []
    for c in cols:
        x = df[c].dropna()
        q1, q3 = x.quantile([0.25, 0.75])
        ric = q3 - q1
        lo, hi = q1 - k * ric, q3 + k * ric
        n_out = int(((x < lo) | (x > hi)).sum())
        filas.append({'Variable': c, 'Límite inf.': lo, 'Límite sup.': hi,
                      'Atípicos': n_out, '% atípicos': n_out / len(x) * 100})
    return pd.DataFrame(filas).set_index('Variable')


def histogramas(df, cols, ncols=4, log_cols=()):
    """Histograma por variable con la media (línea continua) y la mediana (línea discontinua).
    Las variables en `log_cols` se dibujan con eje x logarítmico (solo visualización: los datos
    y la asimetría informada no cambian)."""
    nrows = int(np.ceil(len(cols) / ncols))
    fig, axes = plt.subplots(nrows, ncols, figsize=(4 * ncols, 3 * nrows))
    for ax, c in zip(axes.flat, cols):
        x = df[c].dropna()
        if c in log_cols:
            bins = np.logspace(np.log10(x.min()), np.log10(x.max()), 30)
            ax.set_xscale('log')
        else:
            bins = 30
        ax.hist(x, bins=bins, color=TEAL, alpha=0.6, edgecolor='white')
        ax.axvline(x.mean(), color=BRICK, lw=1.8, label='media')
        ax.axvline(x.median(), color=OCHRE, lw=1.8, ls='--', label='mediana')
        escala = ', escala log' if c in log_cols else ''
        ax.set_title(f'{c}  (asim. = {x.skew():.2f}{escala})', fontsize=10)
    for ax in list(axes.flat)[len(cols):]:
        ax.axis('off')
    axes.flat[0].legend(fontsize=8)
    fig.tight_layout()
    return fig


def boxplots_por_clase(df, cols, clase='diagnostico', ncols=4, log_cols=()):
    """Boxplot de cada variable numérica separado por la clase.
    Las variables en `log_cols` se dibujan con eje y logarítmico (solo visualización, Decisión 7)."""
    niveles = list(COLOR_CLASE)
    nrows = int(np.ceil(len(cols) / ncols))
    fig, axes = plt.subplots(nrows, ncols, figsize=(4 * ncols, 3 * nrows))
    for ax, c in zip(axes.flat, cols):
        datos = [df.loc[df[clase] == g, c].dropna() for g in niveles]
        bp = ax.boxplot(datos, tick_labels=niveles, patch_artist=True, widths=0.55)
        for patch, g in zip(bp['boxes'], niveles):
            patch.set_facecolor(COLOR_CLASE[g]); patch.set_alpha(0.55)
        if c in log_cols:
            ax.set_yscale('log')
        escala = ' (escala log)' if c in log_cols else ''
        ax.set_title(f'{c}{escala}', fontsize=10)
    for ax in list(axes.flat)[len(cols):]:
        ax.axis('off')
    fig.tight_layout()
    return fig


def barras_por_clase(df, cols, clase='diagnostico', ncols=4):
    """Porcentaje de pacientes ckd dentro de cada categoría de cada variable.
    Sobre cada barra se indica el n de la categoría, para no sobreinterpretar las que tienen pocos casos."""
    nrows = int(np.ceil(len(cols) / ncols))
    fig, axes = plt.subplots(nrows, ncols, figsize=(4 * ncols, 2.8 * nrows))
    tasa_global = (df[clase] == 'ckd').mean() * 100
    for ax, c in zip(axes.flat, cols):
        t = df.groupby(c, observed=True)[clase].apply(lambda s: (s == 'ckd').mean() * 100)
        n_cat = df.groupby(c, observed=True)[clase].size()
        barras = ax.bar(t.index.astype(str), t.values, color=BRICK, alpha=0.7)
        for b, n in zip(barras, n_cat.values):
            ax.text(b.get_x() + b.get_width() / 2, b.get_height() - 3, f'n={n}',
                    ha='center', va='top', fontsize=7, color='white')
        ax.axhline(tasa_global, color=INK, ls='--', lw=1)
        ax.set_ylim(0, 118); ax.set_yticks(range(0, 101, 20))
        ax.set_title(c, fontsize=10); ax.set_ylabel('% ckd', fontsize=8)
        ax.tick_params(axis='x', labelsize=8)
    for ax in list(axes.flat)[len(cols):]:
        ax.axis('off')
    fig.tight_layout()
    return fig


def heatmap_corr(corr, titulo, ax):
    """Matriz de correlación triangular con los valores anotados."""
    M = np.ma.masked_array(corr.values, mask=np.triu(np.ones_like(corr.values, dtype=bool), k=1))
    im = ax.imshow(M, cmap='RdBu_r', vmin=-1, vmax=1)
    ax.set_xticks(range(len(corr))); ax.set_xticklabels(corr.columns, rotation=90, fontsize=8)
    ax.set_yticks(range(len(corr))); ax.set_yticklabels(corr.columns, fontsize=8)
    for i in range(len(corr)):
        for j in range(i + 1):
            ax.text(j, i, f'{corr.values[i, j]:.2f}', ha='center', va='center', fontsize=6.5)
    ax.set_title(titulo, fontsize=11)
    return im


# ---------------------------------------------------------------------------
# Frecuencias de variables categóricas (sección 2.4)
# ---------------------------------------------------------------------------

def _conteo(serie):
    """Conteo por categoría, sin faltantes.

    Las ordinales (categóricas ordenadas) conservan su orden natural;
    las nominales se ordenan de mayor a menor frecuencia.
    """
    s = serie.dropna()
    if isinstance(s.dtype, pd.CategoricalDtype) and s.cat.ordered:
        return s.value_counts(sort=False)
    return s.value_counts()


def tabla_frecuencias(df, cols):
    """Frecuencias absolutas y relativas de cada categoría.

    El % se calcula sobre los datos observados de cada variable
    (Decisión 4); los faltantes se informan en una columna aparte.
    """
    filas = []
    for c in cols:
        conteo = _conteo(df[c])
        for categoria, n_cat in conteo.items():
            filas.append({'Variable': c, 'Categoría': categoria, 'n': n_cat,
                          '%': n_cat / conteo.sum() * 100,
                          'n observados': conteo.sum(),
                          'Faltantes': df[c].isna().sum()})
    return pd.DataFrame(filas).set_index(['Variable', 'Categoría'])


def barras_frecuencias(df, cols, ncols=4):
    """Una barra por categoría con su % sobre los datos observados.

    Cada barra muestra el % y el n, para no sobreinterpretar categorías
    con muy pocos pacientes.
    """
    nfilas = int(np.ceil(len(cols) / ncols))
    fig, axes = plt.subplots(nfilas, ncols, figsize=(4 * ncols, 3.2 * nfilas))
    axes = np.atleast_1d(axes).ravel()
    for ax, c in zip(axes, cols):
        conteo = _conteo(df[c])
        pct = conteo / conteo.sum() * 100
        etiquetas = [str(k) for k in conteo.index]
        barras = ax.bar(etiquetas, pct.values, color=TEAL)
        for b, p, n_cat in zip(barras, pct.values, conteo.values):
            ax.text(b.get_x() + b.get_width() / 2, p + 2, f'{p:.1f}%\n(n={n_cat})',
                    ha='center', va='bottom', fontsize=7)
        ax.set_title(f'{c} (n = {conteo.sum()}, faltantes = {df[c].isna().sum()})', fontsize=10)
        ax.set_ylim(0, 125)
        ax.set_yticks(range(0, 101, 20))
        ax.set_ylabel('% de pacientes', fontsize=8)
        ax.tick_params(axis='x', labelsize=7)
    for ax in axes[len(cols):]:
        ax.axis('off')
    fig.tight_layout()
    return fig
