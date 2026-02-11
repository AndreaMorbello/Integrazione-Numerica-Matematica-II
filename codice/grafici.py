"""
grafici.py — Funzioni per la generazione di tutti i grafici della tesina.

Ogni funzione produce un grafico specifico e lo salva in tesina/figure/.
Viene chiamato da confronto.py o può essere eseguito standalone.
"""

import numpy as np
import matplotlib.pyplot as plt
from utils import COLORI, STILI_LINEA, salva_figura, configura_stile


def grafico_convergenza_1d(risultati, titolo="Convergenza metodi 1D"):
    """
    Grafico log-log dell'errore vs numero di punti per i metodi 1D.
    
    Parametri
    ---------
    risultati : dict
        Chiavi: nomi metodi. Valori: dict con "n" e "errori" (array).
    titolo : str
        Titolo del grafico.
    """
    # TODO: implementare
    pass


def grafico_convergenza_2d(risultati, titolo="Convergenza metodi 2D"):
    """Analogo a convergenza_1d ma per i metodi 2D."""
    # TODO: implementare
    pass


def grafico_crossover(risultati, titolo="Crossover dimensionale"):
    """
    Grafico che mostra il punto in cui MC diventa più efficiente
    della quadratura tensoriale al crescere della dimensione.
    """
    # TODO: implementare
    pass


def grafico_punti_montecarlo(punti_dentro, punti_fuori, f, a, b, titolo="Hit-or-miss"):
    """
    Visualizzazione 2D del metodo hit-or-miss:
    punti sopra e sotto la curva con colori diversi.
    """
    # TODO: implementare
    pass


def grafico_istogramma_stime_mc(stime, valore_esatto, titolo="Distribuzione stime MC"):
    """
    Istogramma delle stime Monte Carlo per illustrare il TLC:
    le stime si distribuiscono normalmente attorno al valore esatto.
    """
    # TODO: implementare
    pass


if __name__ == "__main__":
    print("grafici.py: tutti i grafici sono TODO.")
    print("Verranno implementati insieme ai moduli di calcolo.")
