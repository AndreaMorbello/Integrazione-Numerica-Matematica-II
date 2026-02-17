"""
Modulo per l'integrazione numerica in due dimensioni.

Implementa metodi di quadratura basati sul prodotto tensoriale
(trapezi e Simpson) e l'integrazione su domini non rettangolari.
Sfrutta il teorema di Fubini per ricondurre l'integrale doppio
a integrali iterati unidimensionali.

Questo modulo segue l'approccio descritto nel capitolo 4 della tesina.
"""

import numpy as np
from typing import Callable, Optional


def trapezi_2d(f: Callable[[float, float], float],
               a1: float, b1: float,
               a2: float, b2: float,
               n1: int,
               n2: Optional[int] = None) -> float:
    """
    Regola dei trapezi composita in 2D (prodotto tensoriale).

    Approssima l'integrale doppio di f su [a1,b1] x [a2,b2] applicando
    la regola dei trapezi in modo iterato: prima rispetto a y (integrale
    interno), poi rispetto a x (integrale esterno).

    Parametri
    ----------
    f : Callable[[float, float], float]
        Funzione integranda f(x, y).
    a1, b1 : float
        Estremi di integrazione in x.
    a2, b2 : float
        Estremi di integrazione in y.
    n1 : int
        Numero di sottointervalli in x.
    n2 : int, opzionale
        Numero di sottointervalli in y (default: uguale a n1).

    Restituisce
    -----------
    float
        Approssimazione dell'integrale doppio.

    Note
    ----
    Costo computazionale: O(n1 * n2) valutazioni di f.
    Errore: O(h1^2 + h2^2) dove h_k = (b_k - a_k)/n_k.

    Esempio
    -------
    >>> trapezi_2d(lambda x, y: x * y, 0, 1, 0, 1, 50)
    0.25...
    """
    raise NotImplementedError("Da implementare nella prossima sessione")


def simpson_2d(f: Callable[[float, float], float],
               a1: float, b1: float,
               a2: float, b2: float,
               n1: int,
               n2: Optional[int] = None) -> float:
    """
    Regola di Simpson composita in 2D (prodotto tensoriale).

    Approssima l'integrale doppio di f su [a1,b1] x [a2,b2] applicando
    la regola di Simpson in modo iterato. Richiede n1 e n2 pari.

    Parametri
    ----------
    f : Callable[[float, float], float]
        Funzione integranda f(x, y).
    a1, b1 : float
        Estremi di integrazione in x.
    a2, b2 : float
        Estremi di integrazione in y.
    n1 : int
        Numero di sottointervalli in x (deve essere pari).
    n2 : int, opzionale
        Numero di sottointervalli in y (default: uguale a n1, deve essere pari).

    Restituisce
    -----------
    float
        Approssimazione dell'integrale doppio.

    Raises
    ------
    ValueError
        Se n1 o n2 non sono pari.

    Note
    ----
    Costo computazionale: O(n1 * n2) valutazioni di f.
    Errore: O(h1^4 + h2^4).

    Esempio
    -------
    >>> simpson_2d(lambda x, y: x * y, 0, 1, 0, 1, 50)
    0.25...
    """
    raise NotImplementedError("Da implementare nella prossima sessione")


def integrale_dominio_non_rettangolare(
        f: Callable[[float, float], float],
        a: float, b: float,
        y_inf: Callable[[float], float],
        y_sup: Callable[[float], float],
        n: int,
        metodo: str = "simpson") -> float:
    """
    Integrazione su un dominio non rettangolare.

    Calcola l'integrale doppio su un dominio D definito da:
        D = { (x, y) : a <= x <= b,  y_inf(x) <= y <= y_sup(x) }

    Applica il metodo scelto (trapezi o Simpson) in modo iterato,
    adattando i limiti dell'integrale interno a ciascun valore di x.

    Parametri
    ----------
    f : Callable[[float, float], float]
        Funzione integranda f(x, y).
    a, b : float
        Estremi di integrazione in x.
    y_inf : Callable[[float], float]
        Limite inferiore in y come funzione di x.
    y_sup : Callable[[float], float]
        Limite superiore in y come funzione di x.
    n : int
        Numero di punti per dimensione.
    metodo : str
        Metodo di quadratura: "trapezi" o "simpson" (default: "simpson").

    Restituisce
    -----------
    float
        Approssimazione dell'integrale.

    Esempio
    -------
    >>> # Area del disco unitario: integrale di 1 su x^2 + y^2 <= 1
    >>> import numpy as np
    >>> integrale_dominio_non_rettangolare(
    ...     lambda x, y: 1.0, -1, 1,
    ...     lambda x: -np.sqrt(1 - x**2),
    ...     lambda x:  np.sqrt(1 - x**2),
    ...     n=100)
    3.14159...
    """
    raise NotImplementedError("Da implementare nella prossima sessione")


if __name__ == "__main__":
    from utils import FUNZIONI_TEST_2D

    print("=" * 60)
    print("TEST QUADRATURA 2D")
    print("=" * 60)

    for ft in FUNZIONI_TEST_2D:
        print(f"\n{ft['latex']}")
        print(f"  Valore esatto: {ft['esatto']:.10f}")

        for nome, metodo in [("Trapezi 2D", trapezi_2d), ("Simpson 2D", simpson_2d)]:
            try:
                risultato = metodo(ft["f"], ft["a1"], ft["b1"], ft["a2"], ft["b2"], n1=50)
                errore = abs(risultato - ft["esatto"])
                print(f"  {nome:15s}: {risultato:.10f}  (errore: {errore:.2e})")
            except NotImplementedError:
                print(f"  {nome:15s}: NON IMPLEMENTATO")

    # Test dominio non rettangolare: disco unitario
    print(f"\nDisco unitario (area = pi):")
    try:
        risultato = integrale_dominio_non_rettangolare(
            f=lambda x, y: 1.0,
            a=-1.0, b=1.0,
            y_inf=lambda x: -np.sqrt(1 - x**2),
            y_sup=lambda x:  np.sqrt(1 - x**2),
            n=100,
        )
        print(f"  Risultato: {risultato:.10f}  (errore: {abs(risultato - np.pi):.2e})")
    except NotImplementedError:
        print(f"  NON IMPLEMENTATO")
