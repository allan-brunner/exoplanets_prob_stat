import marimo

__generated_with = "0.26.1"
app = marimo.App(width="medium")


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    # Exoplanets

    As defined by Nasa, an exoplanet is any planet that lives boyend our solar system.

    ## Introduction

    This project initially aimed at building a tool that predicted exoplanets parameters using their host star's. Constrained by the timings, it was rethought to be filling "**M**issing **N**ot **A**t **R**andom" (MNAR) data of exoplanets. Due to their nature being far from our sight, it's hard to get all the measurements using a specific measurement. Most of exoplanets doesn't share all the same values depending on the method used to discover, study them, some even doesn't have values at all. The goal is then to find the best method to fill each of the parameters that would be used to train a model capable of predicting other potential exoplanets from their host star parameters.

    ## Dataset

    The given dataset made public by [NASA Exoplanet Archive](https://exoplanetarchive.ipac.caltech.edu/) contains various columns, fields and rows. The 40'000 rows dataset can be shrank down to 6366 unique exoplanets rows by filtering only those with the default flag activated. This flag is provided in order to filter studies, measurements, papers to only keep the most accepted one in the literature. The dataset doesn't account for newly found, discovered exoplanets since the beginning of this study. And as explained below, only a small subset of fields were retained for this study, since a good proportion of them have no meaning in this case.

    ## Fields
    The fields that are studied to be filled are ones that helps in defining the best method to analyze the planet, for example, we won't use Radial Velocity method on a lightweight planet. Also fields that count too less data were put aside since filling work can't be made with enough security. The retained fields are:

    1. **[Mass](#radius):** A massive exoplanet is the preferred target of the Radial Velocity method.
    2. **[Radius](#radius):** A large, thus obstructing exoplanet will be easy to detect with the Transit method.
    3. **[Orbital Period](#orbital-period):** The more the orbital period is large, the more time is needed between measurements with the Transit method.
    4. **[Orbital Eccentricity](#orbital-eccentricity):** Knowing how much the orbit of an exoplanet differs from a perfect circle also helps timing the measurements.
    5. **[Orbital Semi-Major Axis](#orbital-semi-major-axis):** Combined with the orbital period and eccentricity, knowing the length of half the longest axis of the orbit also helps timing the measurements.
    6. **[Equilibrium temperature](#equilibrium-temperature):** Helps understanding the exoplanet's atmosphere.

    The following study searches best ways to fill MNAR data for those 6 fields:
    """)


@app.cell(hide_code=True)
def _():
    # Imports
    import marimo as mo
    import matplotlib.pyplot as plt
    import numpy as np
    import pandas as pd
    import seaborn as sns

    # Load the dataset
    df = pd.read_csv("./exoplanetes_data.csv", skiprows=292, low_memory=False)
    df_default = df[df['default_flag'] == 1]

    # Init theme
    plt.style.use('dark_background')

    custom_params = {
        "figure.facecolor": "black",
        "axes.facecolor": "#1c1c1c",
        "axes.edgecolor": "#333333",
        "grid.color": "#333333",
        "text.color": "white",
        "axes.labelcolor": "white",
        "xtick.color": "white",
        "ytick.color": "white"
    }

    sns.set_theme(style="darkgrid", rc=custom_params)
    return df, df_default, mo, pd


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Orbital Eccentricity

    The orbital eccentricity tells how much the orbit differs from a perfect circle as we can see on the following figure from [wikipedia's orbital eccentricity page](https://en.wikipedia.org/wiki/Orbital_eccentricity) where the red circle is perfect ($\text{ecc} = 0$) and rises by $0.2$ each color up to pink at $\text{ecc = 0.8}$.
    ![Orbital eccentricity illustration from wikipedia](public/orbital_eccentricity_wikipedia.png)
    """)


@app.cell(hide_code=True)
def _(df, df_default, pd):
    print("DEFAULT")
    df_ecc = df_default.dropna(subset='pl_orbeccen')
    print("Perc. Ecc. per default", round(len(df_ecc) / len(df_default) * 100), "% - NB Ecc.:", len(df_ecc), " - NB Tot.:", len(df_default))
    print("Nb err 1 on tot:", len(df_default.dropna(subset='pl_orbeccenerr1')), "NB err 1 on ecc.:", len(df_ecc.dropna(subset='pl_orbeccenerr1')))
    print("Nb err 2 on tot:", len(df_default.dropna(subset='pl_orbeccenerr2')), "nb err 2 on ecc.:", len(df_ecc.dropna(subset='pl_orbeccenerr2')))
    print("Per. err. on ecc.:", round(len(df_default.dropna(subset=['pl_orbeccenerr1', 'pl_orbeccenerr2'])) / len(df_ecc) * 100), "%")

    print("OTHER")
    df_ecc_other = df[df['default_flag'] == 0].dropna(subset = 'pl_orbeccen')
    print("Nb rows with ecc. other than default:", len(df_ecc_other))
    df_ecc_other_grouped = df_ecc_other.groupby('pl_name')
    print("NB unique planets with ecc. other than default:", len(df_ecc_other_grouped))
    df_ecc_merged = pd.merge(df_ecc_other, df_ecc, on=['pl_name'], how="outer", indicator=True)
    df_ecc_not_in_default_with_ecc = df_ecc_merged.loc[df_ecc_merged["_merge"] == 'left_only'].drop("_merge", axis=1)
    print("NB unique planets with ecc. and that aren't in defaults one:", len(df_ecc_not_in_default_with_ecc.groupby('pl_name')))
    print("NB of unique exoplanets to work with:", len(df_ecc_not_in_default_with_ecc.groupby('pl_name')) + len(df_ecc))


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    On the default rows, ~42% of the 6366 contains a value for eccentricity and ~67% of those rows have a positive and negative error value. This makes that 2698 rows can be worked with and 1803 contains errors. Filtering out the default flagged rows, 16'421 rows contains orbital eccentricity values for 4035 unique planets and 2603 extrasolar planets that are not part of the 2698 default rows with eccentricity. This gives 5301 exoplanets eccentricity to work with.
    """)


if __name__ == "__main__":
    app.run()
