import marimo

__generated_with = "0.25.2"
app = marimo.App(width="medium")


@app.cell
def _():
    import marimo as mo

    return (mo,)


@app.cell(hide_code=True)
def _(mo):
    mo.image(
        src="https://raw.githubusercontent.com/ISC-HEI/isc-logos/main/black/ISC%20Logo%20inline%20black%20v3%20-%201500px.png",
        width=450,
    )
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Modules à importer
    """)
    return


@app.cell
def _():
    import numpy as np
    import pandas as pd
    import matplotlib.pyplot as plt
    import seaborn as sns

    return np, pd, plt, sns


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    # Laboratoire 05 : Graphiques et visualisation
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    Un bon graphique vaut souvent mieux qu'un long tableau de chiffres : il permet de repérer en un coup d'œil une tendance, une valeur aberrante ou une différence entre deux groupes. Ce laboratoire a pour objectif de vous faire découvrir les **différentes manières de faire des graphiques en Python**. Vous utiliserez deux bibliothèques :

    - [**Matplotlib**](https://matplotlib.org/stable/api/index.html) : la bibliothèque de base. Elle crée la figure et les axes, et permet de tout dessiner, mais demande souvent plusieurs lignes de code.
    - [**Seaborn**](https://seaborn.pydata.org/api.html) : construite au-dessus de Matplotlib, elle est spécialisée dans les graphiques **statistiques**. Elle travaille directement avec des tableaux pandas et calcule pour vous les histogrammes, les quartiles, les densités, *etc*.

    La première partie du laboratoire est un **tutoriel** : lisez le code, exécutez-le et modifiez les paramètres pour comprendre leur effet. La seconde partie contient les **exercices**.

    Rappel marimo : seule la **dernière expression** d'une cellule est affichée. Pour afficher un graphique, terminez donc la cellule par la figure (`_fig`). Les variables dont le nom commence par `_` sont **locales** à la cellule : vous pouvez réutiliser `_fig` et `_ax` dans toutes les cellules sans conflit.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Partie 1 : Premiers graphiques avec Seaborn
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    Un graphique Matplotlib est composé d'une **figure** (`Figure`, la « feuille ») qui contient un ou plusieurs **axes** (`Axes`, les zones de dessin avec leurs axes x et y). La ligne

    ```python
    fig, ax = plt.subplots(figsize=(8, 3.8))
    ```

    crée une figure de 8 × 3,8 pouces contenant un seul système d'axes. On dessine ensuite **sur** `ax`. Cette manière de faire (dite « orientée objet ») est la plus fiable : on sait toujours sur quel graphique on dessine.

    Pour commencer, voici les notes moyennes (entre 1 et 6) de trois personnes, de 2001 à 2023.
    """)
    return


@app.cell
def _(np, pd):
    # Initialisation des données d'exemple (graine fixée pour obtenir toujours les mêmes valeurs)
    _rng = np.random.default_rng(1)
    annees = np.arange(2001, 2024)

    notes_large = pd.DataFrame(
        {
            "annee": annees,
            "Personne 1": 1 + 5 * _rng.random(len(annees)),
            "Personne 2": 1 + 5 * _rng.random(len(annees)),
            "Personne 3": 1 + 5 * _rng.random(len(annees)),
        }
    )
    notes_large
    return (notes_large,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    Fonctions : **`plt.subplots()`**, **`sns.lineplot()`**, **`ax.set()`**

    Les fonctions Seaborn prennent un tableau (`data=`) et le **nom des colonnes** à utiliser (`x=`, `y=`). Le paramètre `ax=` indique sur quels axes dessiner, `marker=` affiche un symbole sur chaque point et `label=` donne le nom dans la légende. Chaque appel qui reçoit le **même** `ax` dessine par-dessus ce qui existe déjà : on peut ainsi tracer plusieurs courbes sur le même graphique.
    """)
    return


@app.cell
def _(notes_large, plt, sns):
    _fig, _ax = plt.subplots(figsize=(8, 3.8))

    # Trois appels sur les mêmes axes : trois courbes sur le même graphique
    sns.lineplot(data=notes_large, x="annee", y="Personne 1", marker="o", label="Personne 1", ax=_ax)
    sns.lineplot(data=notes_large, x="annee", y="Personne 2", marker="o", label="Personne 2", ax=_ax)
    sns.lineplot(data=notes_large, x="annee", y="Personne 3", marker="o", label="Personne 3", ax=_ax)

    # Titre et noms des axes
    _ax.set(title="Note moyenne par année", xlabel="Année", ylabel="Note moyenne")
    _fig
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    Avec `plt.subplots(1, 3)`, on crée une figure contenant **trois axes côte à côte** : `_axes` est alors un tableau et `_axes[0]` désigne le premier. `sharey=True` force les trois graphiques à utiliser la même échelle en y, ce qui facilite la comparaison. `_fig.tight_layout()` ajuste les marges pour que les titres ne se chevauchent pas.
    """)
    return


@app.cell
def _(notes_large, plt, sns):
    _fig, _axes = plt.subplots(1, 3, figsize=(12, 3.5), sharey=True)

    # Un graphique par personne
    for _ax, _personne, _couleur in zip(_axes, ["Personne 1", "Personne 2", "Personne 3"], ["C0", "C1", "C2"]):
        sns.lineplot(data=notes_large, x="annee", y=_personne, marker="o", color=_couleur, ax=_ax)
        _ax.set(title=_personne, xlabel="Année", ylabel="Note moyenne")

    _fig.tight_layout()
    _fig
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Partie 2 : Courbes et nuages de points

    Fonctions : **`sns.lineplot()`**, **`sns.scatterplot()`**
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### 2.1 - Superposer une courbe et un nuage de points

    On peut aussi mélanger différents types de graphiques sur les mêmes axes.
    """)
    return


@app.cell
def _(notes_large, plt, sns):
    _fig, _ax = plt.subplots(figsize=(8, 3.8))
    sns.lineplot(data=notes_large, x="annee", y="Personne 1", marker="o", label="Personne 1", ax=_ax)
    # Deuxième appel sur les mêmes axes : on ajoute un nuage de points
    sns.scatterplot(data=notes_large, x="annee", y="Personne 2", color="C1", s=60, label="Personne 2", ax=_ax)
    _ax.set(title="Note moyenne par année", xlabel="Année", ylabel="Note moyenne")
    _fig
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### 2.2 - Nuage de points

    Un nuage de points (`scatterplot`) place chaque observation selon deux variables (`x`, `y`). Le paramètre `style=` donne une **forme** de point différente à chaque catégorie, ce qui permet de distinguer des groupes. Voici des mesures relevées sur des serveurs dans deux salles machines.
    """)
    return


@app.cell
def _(np, pd):
    _rng = np.random.default_rng(11)
    _n = 150
    _cpu = _rng.uniform(5, 95, _n)
    mesures = pd.DataFrame(
        {
            "cpu (%)": _cpu.round(1),
            "temperature (°C)": (35 + 0.35 * _cpu + _rng.normal(0, 3, _n)).round(1),
            "salle": _rng.choice(["Salle A", "Salle B"], _n),
        }
    )
    mesures.loc[mesures["salle"] == "Salle B", "temperature (°C)"] += 6
    mesures
    return (mesures,)


@app.cell
def _(mesures, plt, sns):
    _fig, _ax = plt.subplots(figsize=(8, 3.8))
    # Une forme de point par salle
    sns.scatterplot(data=mesures, x="cpu (%)", y="temperature (°C)", style="salle", s=50, ax=_ax)
    _ax.set(title="Température en fonction de la charge CPU")
    _fig
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    Seaborn n'a pas besoin d'un `DataFrame` : on peut aussi lui donner directement des **tableaux** NumPy (ou des listes) avec `x=` et `y=`, sans `data=`. Les axes n'ont alors pas de nom : il faut les nommer avec `ax.set(xlabel=..., ylabel=...)`. Le paramètre `color=` choisit la couleur des points. Cela fonctionne de la même manière pour les autres fonctions, par exemple `sns.histplot(x=tableau)`.
    """)
    return


@app.cell
def _(np, plt, sns):
    # Données sous forme de deux tableaux NumPy (pas de DataFrame)
    _rng = np.random.default_rng(12)
    _taille = _rng.uniform(1, 100, 80)  # taille de 80 fichiers (Mo)
    _duree = 0.08 * _taille + _rng.normal(0, 0.6, 80)  # durée de leur transfert (s)

    _fig, _ax = plt.subplots(figsize=(8, 3.8))
    sns.scatterplot(x=_taille, y=_duree, color="tab:green", ax=_ax)
    _ax.set(title="Durée de transfert en fonction de la taille du fichier", xlabel="Taille (Mo)", ylabel="Durée (s)")
    _fig
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Partie 3 : Histogrammes et diagrammes en barres

    Fonctions : **`sns.histplot()`**, **`sns.barplot()`**

    Attention à ne pas confondre :

    - un **histogramme** montre la **distribution** d'une variable numérique : les valeurs sont regroupées en classes (*bins*) et la hauteur de chaque barre indique combien de valeurs tombent dans la classe ;
    - un **diagramme en barres** montre **une valeur par catégorie** (un effectif, une moyenne, un total, *etc*.).

    Pour cette partie, nous utilisons les temps de réponse (latences, en millisecondes) mesurés sur trois serveurs.
    """)
    return


@app.cell
def _(np, pd):
    _rng = np.random.default_rng(5)
    _n = 300
    latences = pd.DataFrame(
        {
            "serveur": ["Sion"] * _n + ["Lausanne"] * _n + ["Zurich"] * _n,
            "latence": np.concatenate(
                [
                    _rng.gamma(shape=4, scale=5, size=_n),
                    _rng.gamma(shape=9, scale=3, size=_n),
                    _rng.lognormal(mean=3.4, sigma=0.35, size=_n),
                ]
            ).round(1),
        }
    )
    latences
    return (latences,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### 3.1 - Histogramme

    Le paramètre `bins=` fixe le nombre de classes (ou `binwidth=` leur largeur). `alpha=` règle la transparence : 0 = transparent, 1 = opaque.
    """)
    return


@app.cell
def _(latences, plt, sns):
    _fig, _ax = plt.subplots(figsize=(8, 3.8))
    sns.histplot(data=latences, x="latence", bins=40, alpha=1, ax=_ax)
    _ax.set(title="Latence des trois serveurs", xlabel="Latence (ms)", ylabel="Nombre de requêtes")
    _fig
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    Le paramètre `element=` change la manière de dessiner l'histogramme : barres (`"bars"`), escalier (`"step"`) ou polygone reliant le sommet des barres (`"poly"`).
    """)
    return


@app.cell
def _(latences, plt, sns):
    _fig, _axes = plt.subplots(1, 3, figsize=(12, 3.5), sharey=True)
    for _ax, _element in zip(_axes, ["bars", "step", "poly"]):
        sns.histplot(data=latences, x="latence", bins=40, element=_element, ax=_ax)
        _ax.set(title=f'element="{_element}"', xlabel="Latence (ms)")
    _fig.tight_layout()
    _fig
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    Avec `hue=`, on compare les serveurs sur le même graphique : chaque serveur reçoit sa couleur. Le paramètre `multiple=` gère leur superposition : `"layer"` (superposés), `"stack"` (empilés), `"dodge"` (côte à côte) ou `"fill"` (proportions).
    """)
    return


@app.cell
def _(latences, plt, sns):
    _fig, _ax = plt.subplots(figsize=(8, 3.8))
    sns.histplot(data=latences, x="latence", hue="serveur", multiple="stack", bins=40, ax=_ax)
    _ax.set(title='hue + multiple="stack"', xlabel="Latence (ms)", ylabel="Nombre de requêtes")
    _fig
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    Pour un histogramme **horizontal**, il suffit de donner la variable en `y=` au lieu de `x=`.
    """)
    return


@app.cell
def _(latences, plt, sns):
    _fig, _ax = plt.subplots(figsize=(5, 4))
    sns.histplot(data=latences, y="latence", bins=40, color="tab:red", ax=_ax)
    _ax.set(title="Histogramme horizontal", ylabel="Latence (ms)", xlabel="Nombre de requêtes")
    _fig
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### 3.2 - Diagramme en barres

    `sns.barplot()` affiche une valeur par catégorie. Les catégories ne sont pas forcément des nombres.
    """)
    return


@app.cell
def _(plt, sns):
    _fig, _ax = plt.subplots(figsize=(6, 3.5))
    sns.barplot(x=["toto1", "toto2", "toto3"], y=[20, 1, 3], alpha=0.6, ax=_ax)
    _ax.set(title="Exemple de diagramme en barres", ylabel="Note /20")
    _fig
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    Lorsqu'une catégorie contient **plusieurs** valeurs, `barplot` calcule leur **moyenne** et ajoute une barre d'erreur (`errorbar=`) : ici l'écart-type (`"sd"`).
    """)
    return


@app.cell
def _(latences, plt, sns):
    _fig, _ax = plt.subplots(figsize=(6, 3.5))
    sns.barplot(data=latences, x="serveur", y="latence", errorbar="sd", ax=_ax)
    _ax.set(title="Moyenne ± écart-type", xlabel="", ylabel="Latence (ms)")
    _fig
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Partie 4 : Diagramme circulaire

    Fonction : **`ax.pie()`** (Matplotlib)

    Seaborn ne propose **pas** de diagramme circulaire : l'œil humain compare mal des angles et des surfaces, alors qu'il compare très bien des longueurs. Un diagramme en barres est donc presque toujours plus lisible. Si vous avez tout de même besoin d'un « camembert », utilisez Matplotlib. Le paramètre `autopct=` affiche le pourcentage de chaque part.
    """)
    return


@app.cell
def _(plt):
    _fig, _ax = plt.subplots(figsize=(4.5, 4.5))
    _ax.pie([20, 1, 3], labels=["toto1", "toto2", "toto3"], colors=["tab:red", "tab:blue", "tab:green"], autopct="%1.0f %%")
    _ax.set(title="Répartition des notes (%)")
    _fig
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Partie 5 : Comparer des distributions
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### 5.1 - Boîte à moustaches (*box plot*)

    Fonction : **`sns.boxplot()`**

    La boîte à moustaches résume une liste de valeurs avec cinq nombres :

    - la **boîte** va du premier quartile $Q_1$ au troisième quartile $Q_3$ : elle contient la moitié centrale des valeurs ;
    - le **trait central** est la médiane ;
    - les **moustaches** s'étendent jusqu'à la valeur la plus éloignée située à moins de $1{,}5 \times (Q_3 - Q_1)$ de la boîte (paramètre `whis=1.5`) ;
    - les valeurs au-delà des moustaches sont dessinées individuellement : ce sont les **valeurs atypiques** (*outliers*).

    Avec `whis=(0, 100)`, les moustaches vont du minimum au maximum et aucune valeur n'est considérée comme atypique.
    """)
    return


@app.cell
def _(np):
    # Initialisation aléatoire de données
    y_box = 4.0 * np.random.default_rng(3).standard_normal(300)
    return (y_box,)


@app.cell
def _(plt, sns, y_box):
    _fig, _axes = plt.subplots(1, 2, figsize=(8, 4), sharey=True)
    sns.boxplot(y=y_box, whis=1.5, ax=_axes[0])
    _axes[0].set(title="whis=1.5 (par défaut)")
    sns.boxplot(y=y_box, whis=(0, 100), ax=_axes[1])
    _axes[1].set(title="whis=(0, 100) : min et max")
    _fig
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    On obtient une boîte par catégorie en donnant la variable catégorielle en `x=` et la variable numérique en `y=`. Le paramètre `palette=` choisit les couleurs : un nom de palette (`"Set2"`), une liste de couleurs ou un dictionnaire `{catégorie: couleur}`. Une couleur peut être donnée par son nom (`"red"`, `"tab:blue"`) ou par un code hexadécimal (`"#8CC6E6"`).
    """)
    return


@app.cell
def _(latences, plt, sns):
    _fig, _ax = plt.subplots(figsize=(8, 3.8))
    sns.boxplot(data=latences, x="serveur", y="latence", hue="serveur", palette="Set2", ax=_ax)
    _ax.set(title="Latence par serveur", xlabel="", ylabel="Latence (ms)")
    _fig
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### 5.2 - Estimation de densité (KDE)

    Fonction : **`sns.kdeplot()`**

    La **KDE** (*kernel density estimation*) est une version lissée de l'histogramme : elle estime la densité de probabilité des données. Contrairement à la boîte à moustaches, elle montre la *forme* complète de la distribution. `fill=True` colore l'aire sous la courbe.
    """)
    return


@app.cell
def _(latences, plt, sns):
    _fig, _ax = plt.subplots(figsize=(8, 3.8))
    sns.kdeplot(data=latences, x="latence", hue="serveur", fill=True, ax=_ax)
    _ax.set(title="Densité de la latence par serveur", xlabel="Latence (ms)", ylabel="Densité")
    _fig
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Partie 6 : Graphiques marginaux

    Fonction : **`sns.jointplot()`**

    Un graphique marginal affiche la relation entre **deux** variables (au centre) et, dans les marges, la distribution de **chaque** variable prise séparément. Le paramètre `kind=` choisit le type de tracé : `"scatter"`, `"hist"`, `"kde"`, `"hex"` ou `"reg"` (avec une droite de régression).

    Contrairement aux fonctions précédentes, `jointplot` crée **elle-même** sa figure (pas de `plt.subplots()` ni de `ax=`). Elle renvoie une grille de graphiques dont on affiche l'attribut `.figure`.
    """)
    return


@app.cell
def _(np):
    _rng = np.random.default_rng(7)
    x_joint = _rng.standard_normal(200)
    y_joint = 0.6 * x_joint + 0.8 * _rng.standard_normal(200)
    return x_joint, y_joint


@app.cell
def _(sns, x_joint, y_joint):
    _g = sns.jointplot(x=x_joint, y=y_joint, kind="scatter", height=4.5)
    _g.set_axis_labels("x", "y")
    _g.figure
    return


@app.cell
def _(sns, x_joint, y_joint):
    _g = sns.jointplot(x=x_joint, y=y_joint, kind="hist", bins=16, height=4.5)
    _g.set_axis_labels("x", "y")
    _g.figure
    return


@app.cell
def _(sns, x_joint, y_joint):
    _g = sns.jointplot(x=x_joint, y=y_joint, kind="kde", fill=True, height=4.5)
    _g.set_axis_labels("x", "y")
    _g.figure
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    # Exercices
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Exercice 1 : Nuage de points et histogramme

    Affichez **côte à côte** (`plt.subplots(1, 2)`) :

    - à gauche, le nuage de points des données (`abscisse1`, `ordonnee1`) en **rouge** ;
    - à droite, l'histogramme des abscisses en **bleu**.

    Le titre des deux graphiques doit être « Exercice 1 » et aucune légende ne doit apparaître.
    """)
    return


@app.cell
def _(np):
    # Les données à afficher
    _rng = np.random.default_rng(101)
    abscisse1 = 5.0 * _rng.standard_normal(100)
    ordonnee1 = -2.0 * _rng.standard_normal(100)
    return abscisse1, ordonnee1


@app.cell
def _(abscisse1, ordonnee1, plt, sns):
    _fig, _axes = plt.subplots(1, 2)
    for ax in _axes:
        ax.set(title='Exercice 1')
    sns.scatterplot(x=abscisse1, y=ordonnee1, color='red', ax=_axes[0])
    sns.histplot(x=abscisse1, color='blue', ax=_axes[1])
    return


@app.cell
def _():
    return


@app.cell
def _():
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Exercice 3 : Boîtes à moustaches

    Trois classes ont suivi le même cours. Vous souhaitez analyser les notes (sur 100) obtenues au premier examen. Les notes se trouvent dans le fichier `notes_examen.csv`.

    1. Chargez le fichier avec pandas (`pd.read_csv(mo.notebook_dir() / "notes_examen.csv")`).
    2. Tracez une boîte à moustaches par classe. Chaque classe est associée à une couleur : classe 1 en **bleu**, classe 2 en **jaune** et classe 3 en **vert**.
    3. Quelle est votre analyse ?
    """)
    return


@app.cell
def _(mo, pd):
    df = pd.read_csv(mo.notebook_dir() / "notes_examen.csv")
    return (df,)


@app.cell
def _(df, sns):
    sns.boxplot(df, x='classe', y='note', hue='classe', palette=['blue', 'yellow', 'green'])
    return


@app.cell
def _():
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    **Réponse** : Que les médianes sont similaires parmis les 3 classes que la jaune a fait des notes plus centrées entre 40 et 60 avec une tendance plus élevée pour 50-60 alors que les bleus et vertes sont plus équivalentes et disperses, avec la verte la plus variée.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Exercice 4 : Diagramme circulaire ou diagramme en barres ?

    En 2022-2023, voici la répartition des personnes inscrites à la HES-SO par domaine. Affichez ces résultats dans un diagramme circulaire, puis dans un diagramme en barres trié par ordre décroissant. Quel graphique est le plus lisible ? Pourquoi ?
    """)
    return


@app.cell
def _(pd):
    # La répartition des personnes inscrites à afficher
    hesso = pd.DataFrame(
        {
            "domaine": ["Arts Visu.", "Economie", "Ingénierie", "Inter.", "Musique", "Santé", "Social"],
            "etudiants": [1382, 7447, 4489, 55, 1217, 4111, 2569],
        }
    )
    hesso
    return (hesso,)


@app.cell
def _(hesso, plt):
    _fig, _ax = plt.subplots(figsize=(4.5, 4.5))
    _ax.pie(hesso['etudiants'], labels=hesso['domaine'], autopct="%1.0f %%")
    plt.show()
    return


@app.cell
def _(hesso, sns):
    sns.barplot(hesso, x='domaine', y='etudiants', hue='domaine', order=hesso.sort_values(by='etudiants', ascending=False).domaine)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    **Réponse** : Le barplot
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Exercice 5 : Graphiques marginaux

    Voici un nuage de points. Affichez-le avec les trois types de graphiques marginaux vus dans la partie 6 (`kind="scatter"`, `"hist"` et `"kde"`). Le premier doit être **rouge**. Que peut-on dire de la relation entre les deux variables ?
    """)
    return


@app.cell
def _(np):
    # Les données à afficher
    _rng = np.random.default_rng(606)
    abscisse6 = 50.0 * _rng.standard_normal(200)
    ordonnee6 = -2.0 * _rng.standard_normal(200) + 5.0 * _rng.standard_normal(200) * abscisse6 / 50.0
    return abscisse6, ordonnee6


@app.cell
def _(abscisse6, ordonnee6, plt, sns):
    sns.jointplot(x=abscisse6, y=ordonnee6, kind='scatter', color='red')
    plt.xlabel('abscisse')
    plt.ylabel('ordonne')
    return


@app.cell
def _(abscisse6, ordonnee6, plt, sns):
    sns.jointplot(x=abscisse6, y=ordonnee6, kind='hist')
    plt.xlabel('abscisse')
    plt.ylabel('ordonne')
    return


@app.cell
def _(abscisse6, ordonnee6, plt, sns):
    sns.jointplot(x=abscisse6, y=ordonnee6, kind='kde')
    plt.xlabel('abscisse')
    plt.ylabel('ordonne')
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    **Réponse** : Les variables sont les 2 plus fréquente autour de l'origine, en 0;0 en varie dans les diagonales des 4 axes
    """)
    return


if __name__ == "__main__":
    app.run()
