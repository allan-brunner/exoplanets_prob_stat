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
    from sklearn.model_selection import train_test_split
    import re

    return mo, np, pd, plt, sns, train_test_split


@app.cell
def _(pd, sns):
    df = pd.read_csv("./exoplanetes_data.csv", skiprows=292, low_memory=False)
    df_default = df[df['default_flag'] == 1]

    sns.set_theme(style="whitegrid")

    G = 6.67430e-11

    R_SUN_AU = 0.00465047

    M_SUN = 1.98847e30
    M_EARTH = 5.9722e24

    DEFAULT_ALBEDO_BOND = 0
    return DEFAULT_ALBEDO_BOND, M_EARTH, M_SUN, R_SUN_AU, df_default


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Planetary equilibrum temperature `plt_eqt` and Semi-major axis of the planet `pl_orbsmax`

    The temperature equilibrium is a theoritical temperature of a planet would reach if it's energy balance were perfectly stable. In this case it means she emits the same amount of energy that she receives from her star.

    The theory of thermal equilibrium applies perfectly to `black bodies`, which are idealised physical objects that absorb all incident electromagnetic radiation (visible light, UV, X-rays, etc.). Unfortunately, exoplanets are not perfect `black bodies` for many reasons, some of which are as follows:
    - **Clouds, ice, surfaces**: `Black bodies` must absorb the light they receive, but clouds, ice and certain rocks reflect it directly, much like mirrors (albedo).
    - **The planet’s core**: every planet has its own core, which emits energy without absorbing it.
    - **The atmosphere**: certain gases present in the atmosphere (CO₂, H₂O, CH₄) block certain wavelengths, such as infrared rays, and thus trap heat.

    Scientists have chosen to work on the assumption that exoplanets are black bodies, but it is important to understand why they regard this as **theoretical**.

    Applying the Stefan-Boltzmann law to this energy balance yields the standard equation:

    $$T_{\text{eq}} = T_{\star} \sqrt{\frac{R_{\star}}{2a}} (1 - A_B)^{1/4}$$

    - $T{\star}$: surface temperature of the star.
    - $R_{\star}$: radius of the star.
    - $a$: average distance between the planet and its star (semi-major axis).
    - $A_B$: Bond albedo (fraction of light reflected, usually set to $0$ for exoplanets).

    If this law is right, in the dataset we should see a match with the computed formula and those columns
    """)
    return


@app.cell
def _(DEFAULT_ALBEDO_BOND, R_SUN_AU, df_default, np, plt, sns):
    df_eqt = df_default[["pl_eqt", "st_teff", "st_rad", "pl_orbsmax", "discoverymethod"]].dropna().copy()

    def boltzman_law(dataframe, albedo = 0):
        return dataframe["st_teff"] * np.sqrt(dataframe["st_rad"] * R_SUN_AU / (2 * dataframe["pl_orbsmax"])) * (1 - albedo) ** 0.25


    df_eqt["pl_calc_eqt"] = boltzman_law(df_eqt)

    np.pow((1 - DEFAULT_ALBEDO_BOND), 1/4)
    df_eqt = df_eqt.sort_values("pl_calc_eqt").reset_index(drop=True)


    _fig, _ax = plt.subplots(figsize=(10, 5))
    sns.lineplot(data=df_eqt[["pl_eqt", "pl_calc_eqt"]], dashes=False, linewidth=1, ax=_ax)

    _ax.set(
        xlabel="Planets ordered by pl_calc_eqt",
        ylabel="Equilibrium Temperature (K)",
    )

    _fig
    return boltzman_law, df_eqt


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    As can be seen, the archive values of `pl_eqt` follow the Stefan-Boltzmann law closely, apart from a few outliers.

    At the far left, the `pl_calc_eqt` value is very low, whilst `pl_eqt` is high. According to our formula, low temperatures indicate a great distance from their host star. Most of these planets were discovered through direct imaging, and upon further investigation, [NASA’s documentation](https://exoplanetarchive.ipac.caltech.edu/docs/API_PS_columns.html#:~:text=pl%5Feqt,X,-pl%5Feqt%5Freflink) defines `pl_eqt` differently. This is the effective temperature required to match the planet’s measured luminosity, assuming a perfect `black body`. It therefore includes the planet’s internal heat, which is significant for gas giants, whereas our formula only takes stellar heating into account. In short, instead of measuring what arrives, we measure what is emitted.

    The remaining outliers cannot be explained by direct imaging. They may come from publications using different albedo values or heat redistribution assumptions, or from inconsistent data. We will estimate the albedo that best fits the data later on.

    Here is the same graph again but we removes the rows with imaging as discovery method :
    """)
    return


@app.cell
def _(df_eqt, plt, sns):
    df_eqt_no_imaging = df_eqt[df_eqt["discoverymethod"] != "Imaging"]

    _fig, _ax = plt.subplots(figsize=(10, 5))
    sns.lineplot(data=df_eqt_no_imaging[["pl_eqt", "pl_calc_eqt"]], dashes=False, linewidth=1, ax=_ax)

    _ax.set(
        xlabel="Planets ordered by pl_calc_eqt",
        ylabel="Equilibrium Temperature (K)",
    )

    _fig
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    Right, now that we have defined what the equilibrium temperature is and which column is important, we can check whether the dataset is complete for `pl_eqt` and, if there are any missing values, see whether this affects `st_teff`, `st_rad` or `pl_orbsmax`.
    """)
    return


@app.cell
def _(df_default, pd, plt, sns):
    print(f"Missing data percentage for 'pl_eqt': {df_default['pl_eqt'].isna().mean():.2%}")

    linked_columns = ["st_teff", "st_rad", "pl_orbsmax"]

    def labelize(row):
        missing = [c for c in linked_columns if pd.isna(row[c])]
        if not missing:
            return "All present"
        return "Missing: " + ", ".join(missing)

    df_eqt_missing = df_default[df_default["pl_eqt"].isna() & (df_default["discoverymethod"] != "Imaging")].copy()
    df_eqt_missing["label"] = df_eqt_missing.apply(labelize, axis=1)
    df_eqt_missing = df_eqt_missing["label"].value_counts(normalize=True)

    _fig, _ax = plt.subplots(figsize=(10, 5))

    sns.barplot(x=df_eqt_missing.values, y=df_eqt_missing.index, ax=_ax)
    _ax.set_ylabel("")
    _ax.set_title("Which inputs are missing when pl_eqt is missing?")
    plt.tight_layout()
    plt.show()
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    This graph shows that approximately 72% of the planets (`default_flag` = 1) do not have a `pl_eqt` value and that, of these, approximately 34% have the three parameters required by the Stefan-Boltzmann equation, which, as a reminder, are `st_teff`, `st_rad` and `pl_orbsmax`. A first step would therefore be to calculate the `pl_eqt` value directly for these planets, which would immediately make the dataset much more complete.

    There is, however, a catch: we naively set the Bond albedo to 0, which means that each planet absorbs all the light it receives. As mentioned earlier, this is not true for all planets, and not all publications start from the same assumption: many use the value 0, while others use values such as 0.3 (as for Earth).

    Since albedo is unique to each exoplanet, largely unknown, and independent of the other columns in the dataset, we optimize for a single albedo $A_B$ that minimizes the error against the known `pl_eqt` values. We estimate it on 80% of the known planets (“training set”), then verify on the remaining 20% (“validation set”) whether it actually shows better results than $A_B = 0$.
    """)
    return


@app.cell
def _(df_eqt, np, plt, sns, train_test_split):
    _known = df_eqt[df_eqt["discoverymethod"] != "Imaging"]
    _known = _known.groupby("discoverymethod").filter(lambda g: len(g) >= 2)
                                              
    train, test = train_test_split(
        _known, test_size=0.2, stratify=_known["discoverymethod"], random_state=0
    )

    _log_ratio = np.log(train["pl_eqt"] / train["pl_calc_eqt"])

    _albedo = 0.5
    _learning_rate = 0.01
    _losses = []

    for _ in range(3000):
        _residual = _log_ratio - 0.25 * np.log(1 - _albedo)
        _losses.append(_residual.abs().mean())

        _gradient = np.sign(_residual).mean() / (4 * (1 - _albedo))
        _albedo = np.clip(_albedo - _learning_rate * _gradient, 0, 0.99)

    best_albedo = _albedo

    print(f"Train: {len(train)}, Test: {len(test)}")
    print(f"Gradient descent result : {best_albedo:.4f}")

    _fig, (_ax1, _ax2) = plt.subplots(1, 2, figsize=(14, 4))
    _ax1.plot(_losses)
    _ax1.set(xlabel="Iteration", ylabel="Loss", title="Gradient descent on the albedo")


    _bar_colors = ["tab:blue", "tab:orange"]
    _med_colors = ["navy", "crimson"]
    for _a, _bc, _mc in zip([0, best_albedo], _bar_colors, _med_colors):
        _pred = test["pl_calc_eqt"] * (1 - _a) ** 0.25
        _err = (_pred - test["pl_eqt"]).abs() / test["pl_eqt"]
        print(f"Albedo {_a:.3f}: median error {_err.median():.2%}")
        sns.histplot(_err, bins=25, color=_bc, stat="density", alpha=0.4, label=f"Albedo {_a:.3f}", ax=_ax2)
        _ax2.axvline(_err.median(), color=_mc, linestyle="--", label=f"Médiane {_a:.3f} : {_err.median():.3%}")
    
    _ax2.set(xlabel="Relative Error", ylabel="Density", title="Error Distribution")
    _ax2.legend()
    _fig


    return (best_albedo,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    To find the best albedo, I use gradient descent on a loss function. For each planet $i$, I compare the archive temperature with the one I calculated earlier with an albedo of 0, using the logarithm of their ratio:

    $$r_i = \ln\left(\frac{T_{\text{archive},i}}{T_{\text{calc},i}}\right)$$

    If a planet followed the formula perfectly with an albedo $A_B$, we would have $r_i = \frac{1}{4}\ln(1 - A_B)$. The difference between the two is the error:

    $$e_i = r_i - \frac{1}{4}\ln(1 - A_B)$$

    The loss function is the mean absolute error:

    $$L(A_B) = \frac{1}{n}\sum_{i=1}^{n}\left| e_i \right|$$

    I use the absolute error rather than the squared error because the archive contains several outliers, which would otherwise change the result drasticly.

    To minimise $L$, we need its derivative.

    $$\frac{de_i}{dA_B} = \frac{1}{4(1 - A_B)}$$

    The absolute value has a slope of $+1$ when $e_i$ is positive and $-1$ when it is negative, which is simply the sign of $e_i$. Combining this with the previous derivative, we get:
    $$\frac{dL}{dA_B} = \frac{1}{4(1 - A_B)} \cdot \frac{1}{n}\sum_{i=1}^{n}\operatorname{sign}(e_i)$$

    Gradient descent starts from $A_B = 0.5$ and repeatedly moves against this slope, with a learning rate $\eta = 0.01$:

    $$A_B \leftarrow A_B - \eta \, \frac{dL}{dA_B}$$

    The best albedo found is 0.0019 ! We can therefore now fill in the rows with the following columns while minimizing the error.
    """)
    return


@app.cell
def _(best_albedo, boltzman_law, df_default, np):
    df_filled = df_default.copy()

    _to_fill = (
        df_filled["pl_eqt"].isna()
        & boltzman_law(df_filled, best_albedo).notna()
        & (df_filled["discoverymethod"] != "Imaging")
    )

    df_filled["pl_eqt_source"] = np.where(df_filled["pl_eqt"].notna(), "archive", "missing")
    df_filled.loc[_to_fill, "pl_eqt"] = boltzman_law(df_filled, best_albedo)
    df_filled.loc[_to_fill, "pl_eqt_source"] = "boltzmann law"

    print(f"Filled: {_to_fill.sum()} planets")
    print(f"Missing before: {df_default['pl_eqt'].isna().mean():.1%}")
    print(f"Missing after:  {df_filled['pl_eqt'].isna().mean():.1%}")
    print(df_filled["pl_eqt_source"].value_counts())
    return (df_filled,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    As the figures above show, we were able to populate 1,572 planets using only physics, based on Boltzmann's law.

    We now need to examine the actual temperatures where `pl_orbsmax` is missing. Fortunately, another law allows us to calculate the average distance of a planet from its star based on the star’s mass `st_mass` and the planet’s orbital period around it, `pl_orbper`. This is Kepler’s third law, which is expressed as follows:

    $$a^3 = \frac{G (M_\star + M_p)}{4\pi^2}  P^2$$

    - $a$ `pl_orbsxmax`: Semi-major axis of the planet in Astronomical Units (AU)
    - $G$: Universal gravitational constant ($\approx 6.67430 \times 10^{-11}\ \text{m}^3\,\text{kg}^{-1}\,\text{s}^{-2}$)
    - $M_\star$ `st_mass` : Mass of the host star in Solar masses ($M_\odot$)
    - $m_p$ `pl_masse`: Mass of the orbiting planet in Earth masses ($M_\oplus$)
    - $P$ `pl_orbper`: Orbital period of the orbiting planet in days

    As you may have noticed earlier, I didn't mention the exoplanet's mass, and I did that on purpose because:

    $$M_\star + M_p \approx M_\star$$
    """)
    return


@app.cell
def _(M_EARTH, M_SUN, df_default, plt, sns):
    df_comp_mp_ms = df_default.loc[
        df_default["pl_masse"].notna() & df_default["st_mass"].notna(), 
        ["pl_masse", "st_mass"]
    ].copy()


    M_SUN_EARTH_RATIO = M_SUN / M_EARTH
    print(f"Unit ratio : {M_SUN_EARTH_RATIO}")

    df_comp_mp_ms['Mp_to_Msun'] = df_comp_mp_ms['pl_masse'] / M_SUN_EARTH_RATIO
    df_comp_mp_ms["Mp_Ms_Ratio"] = df_comp_mp_ms['Mp_to_Msun'] / df_comp_mp_ms['st_mass']


    _fig, _ax = plt.subplots(figsize=(10, 5))
    sns.histplot(df_comp_mp_ms['Mp_Ms_Ratio'], bins=50, ax=_ax)
    _ax.set_ylabel("Exoplanet count")
    _ax.set_xlabel("Ratio Mp - Msun")
    plt.show()

    print(f"Planet - Star comparison : {len(df_comp_mp_ms)}")
    print(f"Mass median of mp / M* : {df_comp_mp_ms['Mp_Ms_Ratio'].median():.5f}")
    print(f"Avg median of mp / M* : {df_comp_mp_ms['Mp_Ms_Ratio'].mean():.5f}")
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    This approximation is valid given the units used, since the Earth's mass is 330,000 times smaller than that of the Sun. This will allow us to remove a column on which we rely to complete the dataset with an approximation that has a median of 0.0005 and a mean of 0.006.

    We can rewrite the equation using factorization to clearly illustrate the approximation. Note that $\frac{M_p}{M_\star}$ is an extremely small value as we have shown.

    $$ M_\star + M_p = M_\star * (1 + \frac{M_p}{M_\star}) \rightarrow M_\star + M_p \approx M_\star $$
    """)
    return


@app.cell
def _(df_filled):
    _is_na = df_filled["pl_orbsmax"].isna()

    _to_fill = (
        _is_na
        & df_filled["st_mass"].notna()
        & df_filled["pl_orbper"].notna()
    )
    return


if __name__ == "__main__":
    app.run()
