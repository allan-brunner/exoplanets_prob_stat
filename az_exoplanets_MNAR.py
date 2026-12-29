import marimo

__generated_with = "0.25.2"
app = marimo.App(width="medium")


@app.cell
def _():
    import marimo as mo
    import pandas as pd
    import seaborn as sns
    import numpy as np
    import matplotlib.pyplot as plt
    import re

    return mo, np, pd, plt, sns


@app.cell
def _(pd, sns):
    df = pd.read_csv("./exoplanetes_data.csv", skiprows=292, low_memory=False)
    df_default = df[df['default_flag'] == 1]

    sns.set_theme(style="whitegrid")

    R_SUN_AU = 0.00465047
    ALBEDO_BOND = 0
    return ALBEDO_BOND, R_SUN_AU, df_default


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Planetary equilibrum temperature `plt_eqt`

    The temperature equilibrium is a theoritical temperature of a planet would reach if it's energy balance were perfectly stable. In this case it means she emits the same amount of energy that she receives from her star.

    The theory of thermal equilibrium applies perfectly to `black bodies`, which are idealised physical objects that absorb all incident electromagnetic radiation (visible light, UV, X-rays, etc.). Unfortunately, exoplanets are not perfect `black bodies` for many reasons, some of which are as follows:
    - **Clouds, ice, surfaces**: `Black bodies` must absorb the light they receive, but clouds, ice and certain rocks reflect it directly, much like mirrors (albedo).
    - **The planet’s core**: every planet has its own core, which emits energy without absorbing it.
    - **The atmosphere**: certain gases present in the atmosphere (CO₂, H₂O, CH₄) block certain wavelengths, such as infrared rays, and thus trap heat.

    Scientists have chosen to work on the assumption that exoplanets are black bodies, but it is important to understand why they regard this as **theoretical**.

    Applying the Stefan-Boltzmann law to this energy balance yields the standard equation:

    $$T{\text{eq}} = T{\star} \sqrt{\frac{R_{\star}}{2a}} (1 - A_B)^{1/4}$$

    - $T{\star}$: surface temperature of the star.
    - $R_{\star}$: radius of the star.
    - $a$: average distance between the planet and its star (semi-major axis).
    - $A_B$: Bond albedo (fraction of light reflected, usually set to $0$ for exoplanets).

    If this law is right, in the dataset we should see a match with the computed formula and those columns
    """)
    return


@app.cell
def _(ALBEDO_BOND, R_SUN_AU, df_default, np, plt, sns):
    df_teqt = df_default[["pl_eqt", "st_teff", "st_rad", "pl_orbsmax", "discoverymethod"]].dropna().copy()


    df_teqt["pl_calc_eqt"] = df_teqt["st_teff"] * np.sqrt(df_teqt["st_rad"] * R_SUN_AU / (2 * df_teqt["pl_orbsmax"])) * np.pow((1 - ALBEDO_BOND), 1/4)
    df_teqt = df_teqt.sort_values("pl_calc_eqt").reset_index(drop=True)


    _fig, _ax = plt.subplots(figsize=(10, 5))
    sns.lineplot(data=df_teqt[["pl_eqt", "pl_calc_eqt"]], dashes=False, linewidth=1, ax=_ax)

    _ax.set(
        xlabel="Planets ordered by pl_calc_eqt",
        ylabel="Equilibrium Temperature (K)",
    )

    _fig
    return (df_teqt,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    As can be seen, our calculated values correspond closely to the `pl_eqt` values, but a few outliers remain.

    At the far left, the `pl_calc_eqt` value is very low, whilst `pl_eqt` is high. According to our formula, low temperatures indicate a great distance from their host star. Most of these planets were discovered through direct imaging, and upon further investigation, [NASA’s documentation](https://exoplanetarchive.ipac.caltech.edu/docs/API_PS_columns.html#:~:text=pl%5Feqt,X,-pl%5Feqt%5Freflink) defines `pl_eqt` differently. This is the effective temperature required to match the planet’s measured luminosity, assuming a perfect `black body`. It therefore includes the planet’s internal heat, which is significant for gas giants, whereas our formula only takes stellar heating into account. In short, instead of measuring what arrives, we measure what is emitted.

    The remaining outliers cannot be explained by direct imaging. Thîs is may due from different assumptions regarding the albedo parameter or the redistribution of heat, or even from inconsistent data.

    Here is the same graph again but we removes the rows with imaging as discovery method :
    """)
    return


@app.cell
def _(df_teqt, plt, sns):
    df_teqt2 = df_teqt[df_teqt["discoverymethod"] != "Imaging"]

    fig, ax = plt.subplots(figsize=(10, 5))
    sns.lineplot(data=df_teqt2[["pl_eqt", "pl_calc_eqt"]], dashes=False, linewidth=1, ax=ax)

    ax.set(
        xlabel="Planets ordered by pl_calc_eqt",
        ylabel="Equilibrium Temperature (K)",
    )

    fig
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
 
    """)
    return


if __name__ == "__main__":
    app.run()
