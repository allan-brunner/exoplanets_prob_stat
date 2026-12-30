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

    ## Fields
    The fields that are studied to be filled are ones that helps in defining the best method to analyze the planet, for example, we won't use Radial Velocity method on a lightweight planet. Also fields that count too less data were put aside since filling work can't be made with enough security. The retained fields are:

    1. **Mass:** A massive exoplanet is the preferred target of the Radial Velocity method.
    2. **Radius:** A large, thus obstructing exoplanet will be easy to detect with the Transit method.
    3. **Orbital Period:** The more the orbital period is large, the more time is needed between measurements with the Transit method.
    4. **Orbital Eccentricity:** Knowing how much the orbit of an exoplanet differs from a perfect circle also helps timing the measurements.
    5. **Orbital Semi-Major Axis:** Combined with the orbital period and eccentricity, knowing the length of half the longest axis of the orbit also helps timing the measurements.
    6. **Equilibrium temperature:** Helps understanding the exoplanet's atmosphere.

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
    return (mo,)


if __name__ == "__main__":
    app.run()
