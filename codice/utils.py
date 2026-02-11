"""
utils.py — Utilità condivise per il progetto di integrazione numerica.

Contiene:
- Configurazione globale dello stile grafico (matplotlib)
- Funzioni test con primitiva nota (per verifica di correttezza)
- Costanti e helper comuni
"""

import numpy as np
import matplotlib.pyplot as plt
import os

# ══════════════════════════════════════════
# Stile grafico coerente per tutto il progetto
# ══════════════════════════════════════════

# Palette colori del progetto (colorblind-friendly)
COLORI = {
    "trapezi":    "#2196F3",   # blu
    "simpson":    "#4CAF50",   # verde
    "punto_medio": "#FF9800",  # arancione
    "montecarlo": "#E91E63",   # rosa/rosso
    "adattiva":   "#9C27B0",   # viola
    "scipy":      "#607D8B",   # grigio
    "esatto":     "#000000",   # nero
}

# Stili linea per distinguere i metodi anche in bianco e nero
STILI_LINEA = {
    "trapezi":     "-o",
    "simpson":     "-s",
    "punto_medio": "-^",
    "montecarlo":  "-d",
    "adattiva":    "-v",
    "scipy":       "--x",
}

def configura_stile():
    """Applica lo stile grafico globale del progetto."""
    plt.rcParams.update({
        "figure.figsize": (8, 5),
        "figure.dpi": 150,
        "savefig.dpi": 300,
        "savefig.bbox": "tight",
        "font.size": 12,
        "axes.titlesize": 14,
        "axes.labelsize": 12,
        "legend.fontsize": 10,
        "xtick.labelsize": 10,
        "ytick.labelsize": 10,
        "lines.linewidth": 1.5,
        "lines.markersize": 5,
        "axes.grid": True,
        "grid.alpha": 0.3,
        "axes.spines.top": False,
        "axes.spines.right": False,
        "text.usetex": False,       # True se LaTeX è installato
        "font.family": "serif",
    })

# Applica lo stile all'importazione del modulo
configura_stile()


# ══════════════════════════════════════════
# Directory per salvare le figure
# ══════════════════════════════════════════

# Percorso relativo alla cartella figure/ della tesina
CARTELLA_FIGURE = os.path.join(os.path.dirname(__file__), "..", "tesina", "figure")

def salva_figura(fig, nome, formati=("pdf", "png")):
    """
    Salva una figura nella cartella tesina/figure/ in più formati.
    
    Parametri
    ---------
    fig : matplotlib.figure.Figure
        La figura da salvare.
    nome : str
        Nome del file (senza estensione).
    formati : tuple
        Formati di esportazione (default: PDF e PNG).
    """
    os.makedirs(CARTELLA_FIGURE, exist_ok=True)
    for fmt in formati:
        percorso = os.path.join(CARTELLA_FIGURE, f"{nome}.{fmt}")
        fig.savefig(percorso)
        print(f"  Salvato: {percorso}")


# ══════════════════════════════════════════
# Funzioni test con valore esatto noto
# ══════════════════════════════════════════

# Ogni funzione test è un dizionario con:
#   "f":      la funzione integranda
#   "a", "b": estremi di integrazione
#   "esatto": valore esatto dell'integrale
#   "nome":   nome leggibile
#   "latex":  formula LaTeX per i grafici

FUNZIONI_TEST_1D = [
    {
        "f": lambda x: x**2,
        "a": 0.0, "b": 1.0,
        "esatto": 1.0 / 3.0,
        "nome": "x²",
        "latex": r"$\int_0^1 x^2 \, dx = 1/3$",
    },
    {
        "f": lambda x: np.sin(x),
        "a": 0.0, "b": np.pi,
        "esatto": 2.0,
        "nome": "sin(x)",
        "latex": r"$\int_0^{\pi} \sin(x) \, dx = 2$",
    },
    {
        "f": lambda x: np.exp(x),
        "a": 0.0, "b": 1.0,
        "esatto": np.e - 1.0,
        "nome": "exp(x)",
        "latex": r"$\int_0^1 e^x \, dx = e - 1$",
    },
    {
        "f": lambda x: 1.0 / (1.0 + x**2),
        "a": 0.0, "b": 1.0,
        "esatto": np.pi / 4.0,
        "nome": "1/(1+x²)",
        "latex": r"$\int_0^1 \frac{1}{1+x^2} \, dx = \pi/4$",
    },
    {
        "f": lambda x: np.sqrt(x),
        "a": 0.0, "b": 1.0,
        "esatto": 2.0 / 3.0,
        "nome": "√x",
        "latex": r"$\int_0^1 \sqrt{x} \, dx = 2/3$",
    },
]

# Funzioni test 2D: integrali su [a1,b1] x [a2,b2]
FUNZIONI_TEST_2D = [
    {
        "f": lambda x, y: x * y,
        "a1": 0.0, "b1": 1.0,
        "a2": 0.0, "b2": 1.0,
        "esatto": 0.25,
        "nome": "xy su [0,1]²",
        "latex": r"$\int_0^1 \int_0^1 xy \, dx \, dy = 1/4$",
    },
    {
        "f": lambda x, y: np.sin(x) * np.cos(y),
        "a1": 0.0, "b1": np.pi,
        "a2": 0.0, "b2": np.pi / 2,
        "esatto": 2.0,
        "nome": "sin(x)cos(y)",
        "latex": r"$\int_0^{\pi} \int_0^{\pi/2} \sin(x)\cos(y) \, dy \, dx = 2$",
    },
    {
        "f": lambda x, y: x**2 + y**2,
        "a1": 0.0, "b1": 1.0,
        "a2": 0.0, "b2": 1.0,
        "esatto": 2.0 / 3.0,
        "nome": "x²+y² su [0,1]²",
        "latex": r"$\int_0^1 \int_0^1 (x^2 + y^2) \, dx \, dy = 2/3$",
    },
]

# Funzione test per Monte Carlo in dimensione generica
def sfera_unitaria_volume(d):
    """Volume esatto della sfera unitaria in R^d."""
    from math import gamma, pi
    return (pi ** (d / 2)) / gamma(d / 2 + 1)

def indicatrice_sfera(x):
    """
    Indicatrice della sfera unitaria: 1 se ||x|| <= 1, 0 altrimenti.
    x può essere un array (n_punti, d).
    """
    return (np.sum(x**2, axis=-1) <= 1.0).astype(float)


if __name__ == "__main__":
    # Verifica rapida
    print("Funzioni test 1D:")
    for ft in FUNZIONI_TEST_1D:
        print(f"  {ft['nome']}: valore esatto = {ft['esatto']:.10f}")
    
    print("\nFunzioni test 2D:")
    for ft in FUNZIONI_TEST_2D:
        print(f"  {ft['nome']}: valore esatto = {ft['esatto']:.10f}")
    
    print(f"\nVolume sfera unitaria in R^3: {sfera_unitaria_volume(3):.10f}")
    print(f"  (atteso: 4π/3 = {4*np.pi/3:.10f})")
    
    print("\nStile grafico configurato correttamente.")
