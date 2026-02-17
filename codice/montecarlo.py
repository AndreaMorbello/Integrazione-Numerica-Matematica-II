"""
Modulo per l'integrazione Monte Carlo in dimensione generica.

Implementa il metodo Monte Carlo base (campionamento uniforme),
il campionamento stratificato per la riduzione della varianza,
e il metodo hit-or-miss per la visualizzazione geometrica.

Questo modulo segue l'approccio descritto nel capitolo 5 della tesina.
"""

import numpy as np
from typing import Callable, Dict, Optional, Any
from numpy.typing import NDArray


def montecarlo_base(f: Callable[[NDArray], NDArray],
                    dominio: NDArray,
                    n: int,
                    seed: Optional[int] = None) -> Dict[str, Any]:
    """
    Integrazione Monte Carlo base con campionamento uniforme.

    Stima l'integrale di f sul dominio generando n punti uniformi
    e calcolando la media dei valori di f moltiplicata per il volume
    del dominio. La stima dell'errore si basa sul teorema centrale
    del limite.

    Parametri
    ----------
    f : Callable[[NDArray], NDArray]
        Funzione integranda. Accetta un array di forma (n, d)
        e restituisce un array di forma (n,).
    dominio : NDArray di forma (d, 2)
        Ogni riga [a_i, b_i] definisce gli estremi nella dimensione i.
        Esempio 2D: [[0, 1], [0, 1]] per il quadrato unitario.
    n : int
        Numero di punti campionati.
    seed : int, opzionale
        Seme per il generatore di numeri casuali (per riproducibilita').

    Restituisce
    -----------
    Dict[str, Any]
        Dizionario con chiavi:
        - "stima": float, valore stimato dell'integrale
        - "errore": float, stima dell'errore standard
        - "punti": NDArray (n, d), punti campionati
        - "valori": NDArray (n,), valori f(x_i)

    Note
    ----
    Errore standard: sigma / sqrt(n), dove sigma e' la deviazione
    standard di f sui punti campionati. Convergenza: O(1/sqrt(n)),
    indipendente dalla dimensione d.

    Esempio
    -------
    >>> dominio = np.array([[0, 1]])
    >>> f = lambda x: x[:, 0]**2
    >>> ris = montecarlo_base(f, dominio, n=100000, seed=42)
    >>> abs(ris["stima"] - 1/3) < 0.01
    True
    """
    raise NotImplementedError("Da implementare nella prossima sessione")


def montecarlo_stratificato(f: Callable[[NDArray], NDArray],
                            dominio: NDArray,
                            n_per_strato: int,
                            strati_per_dim: Optional[int] = None,
                            seed: Optional[int] = None) -> Dict[str, Any]:
    """
    Integrazione Monte Carlo con campionamento stratificato.

    Divide il dominio in strati (celle uniformi ottenute dal prodotto
    cartesiano di suddivisioni per dimensione) e campiona un numero
    fisso di punti per strato. La stratificazione riduce la varianza
    rispetto al campionamento uniforme puro.

    Parametri
    ----------
    f : Callable[[NDArray], NDArray]
        Funzione integranda.
    dominio : NDArray di forma (d, 2)
        Estremi del dominio per ogni dimensione.
    n_per_strato : int
        Numero di punti campionati in ciascuno strato.
    strati_per_dim : int, opzionale
        Numero di strati per dimensione. Se non specificato, viene
        scelto automaticamente in base al numero totale di punti.
    seed : int, opzionale
        Seme per il generatore di numeri casuali.

    Restituisce
    -----------
    Dict[str, Any]
        Dizionario con chiavi:
        - "stima": float, valore stimato
        - "errore": float, stima dell'errore standard
        - "n_totale": int, numero totale di punti usati

    Esempio
    -------
    >>> dominio = np.array([[0, 1]])
    >>> f = lambda x: x[:, 0]**2
    >>> ris = montecarlo_stratificato(f, dominio, n_per_strato=10,
    ...                               strati_per_dim=10, seed=42)
    >>> abs(ris["stima"] - 1/3) < 0.01
    True
    """
    raise NotImplementedError("Da implementare nella prossima sessione")


def montecarlo_hit_or_miss(f: Callable[[float], float],
                           dominio: tuple,
                           f_max: float,
                           n: int,
                           seed: Optional[int] = None) -> Dict[str, Any]:
    """
    Metodo hit-or-miss (accettazione-rifiuto) per visualizzazione.

    Illustra l'idea geometrica del Monte Carlo: genera n punti
    uniformi nel rettangolo [a,b] x [0, f_max] e conta quanti
    cadono sotto la curva y = f(x). Il rapporto dei punti accettati
    per l'area del rettangolo fornisce la stima dell'integrale.

    Parametri
    ----------
    f : Callable[[float], float]
        Funzione integranda (deve essere non-negativa su [a,b]).
    dominio : tuple (a, b)
        Estremi di integrazione (solo 1D).
    f_max : float
        Limite superiore di f sull'intervallo [a,b].
    n : int
        Numero di punti casuali generati.
    seed : int, opzionale
        Seme per il generatore di numeri casuali.

    Restituisce
    -----------
    Dict[str, Any]
        Dizionario con chiavi:
        - "stima": float, valore stimato dell'integrale
        - "punti_dentro": NDArray, punti (x, y) sotto la curva
        - "punti_fuori": NDArray, punti (x, y) sopra la curva
        - "rapporto": float, frazione di punti accettati

    Esempio
    -------
    >>> import numpy as np
    >>> ris = montecarlo_hit_or_miss(np.sin, (0, np.pi), 1.0, 10000, seed=42)
    >>> abs(ris["stima"] - 2.0) < 0.1
    True
    """
    raise NotImplementedError("Da implementare nella prossima sessione")


if __name__ == "__main__":
    from utils import FUNZIONI_TEST_1D, indicatrice_sfera, sfera_unitaria_volume

    print("=" * 60)
    print("TEST MONTE CARLO")
    print("=" * 60)

    # Test 1D
    print("\n--- Monte Carlo base in 1D ---")
    for ft in FUNZIONI_TEST_1D[:3]:
        dominio = np.array([[ft["a"], ft["b"]]])
        f_1d = lambda x, _f=ft["f"]: _f(x[:, 0])
        try:
            risultato = montecarlo_base(f_1d, dominio, n=100000, seed=42)
            errore = abs(risultato["stima"] - ft["esatto"])
            print(f"  {ft['nome']:15s}: stima = {risultato['stima']:.6f}, "
                  f"errore = {errore:.2e}, err_std = {risultato['errore']:.2e}")
        except NotImplementedError:
            print(f"  {ft['nome']:15s}: NON IMPLEMENTATO")

    # Test alta dimensione: volume sfera unitaria
    print("\n--- Volume sfera unitaria (MC base) ---")
    for d in [2, 3, 5, 10]:
        dominio = np.array([[-1.0, 1.0]] * d)
        esatto = sfera_unitaria_volume(d)
        try:
            risultato = montecarlo_base(indicatrice_sfera, dominio, n=500000, seed=42)
            errore = abs(risultato["stima"] - esatto)
            print(f"  d={d:2d}: stima = {risultato['stima']:.6f}, "
                  f"esatto = {esatto:.6f}, errore = {errore:.2e}")
        except NotImplementedError:
            print(f"  d={d:2d}: NON IMPLEMENTATO")
