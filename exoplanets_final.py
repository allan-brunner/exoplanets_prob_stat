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
    """)


@app.cell(hide_code=True)
def _():
    # Imports
    import marimo as mo
    import seaborn as sns
    import matplotlib.pyplot as plt
    import numpy as np

    return (mo,)


if __name__ == "__main__":
    app.run()
