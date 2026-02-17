"""
Modulo per la generazione di tutti i grafici della tesina.

Ogni funzione produce un grafico specifico e lo salva in tesina/figure/.
Viene chiamato da confronto.py o puo' essere eseguito standalone.

Questo modulo segue l'approccio descritto nel capitolo 6 della tesina.
"""

import numpy as np
import matplotlib.pyplot as plt
from typing import Dict, Optional
from numpy.typing import NDArray

from utils import COLORI, STILI_LINEA, salva_figura, configura_stile


def grafico_convergenza_1d(risultati: Dict[str, Dict[str, NDArray]],
                           titolo: str = "Convergenza metodi 1D") -> None:
    """
    Grafico log-log dell'errore vs numero di punti per i metodi 1D.

    Parametri
    ----------
    risultati : Dict[str, Dict[str, NDArray]]
        Chiavi: nomi metodi. Valori: dict con "n" e "errori" (array).
    titolo : str
        Titolo del grafico.
    """
    raise NotImplementedError("Da implementare nella prossima sessione")


def grafico_convergenza_2d(risultati: Dict[str, Dict[str, NDArray]],
                           titolo: str = "Convergenza metodi 2D") -> None:
    """
    Grafico log-log dell'errore vs numero di punti per i metodi 2D.

    Parametri
    ----------
    risultati : Dict[str, Dict[str, NDArray]]
        Chiavi: nomi metodi. Valori: dict con "n" e "errori".
    titolo : str
        Titolo del grafico.
    """
    raise NotImplementedError("Da implementare nella prossima sessione")


def grafico_crossover(risultati: Dict[int, Dict[str, float]],
                      titolo: str = "Crossover dimensionale") -> None:
    """
    Grafico che mostra il punto in cui MC diventa piu' efficiente
    della quadratura tensoriale al crescere della dimensione.

    Parametri
    ----------
    risultati : Dict[int, Dict[str, float]]
        Per ogni dimensione d, costi dei due approcci.
    titolo : str
        Titolo del grafico.
    """
    raise NotImplementedError("Da implementare nella prossima sessione")


def grafico_punti_montecarlo(punti_dentro: NDArray,
                             punti_fuori: NDArray,
                             f: callable,
                             a: float, b: float,
                             titolo: str = "Hit-or-miss") -> None:
    """
    Visualizzazione 2D del metodo hit-or-miss.

    Mostra i punti sotto la curva (accettati) e sopra la curva
    (rifiutati) con colori diversi, sovrapposti al grafico di f.

    Parametri
    ----------
    punti_dentro : NDArray di forma (k, 2)
        Punti (x, y) sotto la curva.
    punti_fuori : NDArray di forma (m, 2)
        Punti (x, y) sopra la curva.
    f : callable
        Funzione integranda.
    a, b : float
        Estremi dell'intervallo.
    titolo : str
        Titolo del grafico.
    """
    raise NotImplementedError("Da implementare nella prossima sessione")


def grafico_istogramma_stime_mc(stime: NDArray,
                                valore_esatto: float,
                                titolo: str = "Distribuzione stime MC") -> None:
    """
    Istogramma delle stime Monte Carlo per illustrare il TLC.

    Le stime ripetute si distribuiscono normalmente attorno al valore
    esatto, con deviazione standard che decresce come 1/sqrt(n).

    Parametri
    ----------
    stime : NDArray di forma (k,)
        Stime ottenute da k ripetizioni indipendenti.
    valore_esatto : float
        Valore analitico dell'integrale.
    titolo : str
        Titolo del grafico.
    """
    raise NotImplementedError("Da implementare nella prossima sessione")


if __name__ == "__main__":
    print("grafici.py: tutti i grafici sono da implementare.")
    print("Verranno completati insieme ai moduli di calcolo.")
