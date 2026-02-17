"""
Modulo per l'integrazione numerica in una dimensione.

Implementa i metodi classici di quadratura: rettangoli (punto medio),
trapezi, Simpson e quadratura adattiva. Ogni funzione calcola
un'approssimazione dell'integrale definito e, dove possibile, fornisce
informazioni sull'errore atteso.

Questo modulo segue l'approccio descritto nel capitolo 3 della tesina.
"""

import numpy as np
from typing import Callable, Tuple


def punto_medio(f: Callable[[float], float],
                a: float,
                b: float,
                n: int) -> float:
    """
    Regola del punto medio composita (rettangoli).

    Approssima l'integrale di f su [a,b] valutando f nel punto medio
    di ciascuno degli n sottointervalli di uguale ampiezza.

    Parametri
    ----------
    f : Callable[[float], float]
        Funzione integranda.
    a : float
        Estremo sinistro di integrazione.
    b : float
        Estremo destro di integrazione.
    n : int
        Numero di sottointervalli.

    Restituisce
    -----------
    float
        Approssimazione di integrale_a^b f(x) dx.

    Note
    ----
    Errore teorico: O(h^2) dove h = (b-a)/n.
    Per f in C^2([a,b]):
        E_n = (b-a)/24 * h^2 * f''(xi)  per qualche xi in (a,b).

    Esempio
    -------
    >>> punto_medio(lambda x: x**2, 0, 1, 100)
    0.33333...
    """
    raise NotImplementedError("Da implementare nella prossima sessione")


def trapezi(f: Callable[[float], float],
            a: float,
            b: float,
            n: int) -> float:
    """
    Regola dei trapezi composita.

    Approssima l'integrale di f su [a,b] collegando i valori di f
    nei nodi della partizione con segmenti rettilinei e sommando
    le aree dei trapezi risultanti.

    Parametri
    ----------
    f : Callable[[float], float]
        Funzione integranda.
    a : float
        Estremo sinistro di integrazione.
    b : float
        Estremo destro di integrazione.
    n : int
        Numero di sottointervalli.

    Restituisce
    -----------
    float
        Approssimazione di integrale_a^b f(x) dx.

    Note
    ----
    Errore teorico: O(h^2) dove h = (b-a)/n.
    Per f in C^2([a,b]):
        E_n = -(b-a)/12 * h^2 * f''(xi)  per qualche xi in (a,b).

    Esempio
    -------
    >>> trapezi(lambda x: x**2, 0, 1, 100)
    0.33333...
    """
    raise NotImplementedError("Da implementare nella prossima sessione")


def simpson(f: Callable[[float], float],
            a: float,
            b: float,
            n: int) -> float:
    """
    Regola di Simpson composita.

    Approssima l'integrale di f su [a,b] interpolando f con parabole
    su coppie di sottointervalli adiacenti. Richiede n pari.

    Parametri
    ----------
    f : Callable[[float], float]
        Funzione integranda.
    a : float
        Estremo sinistro di integrazione.
    b : float
        Estremo destro di integrazione.
    n : int
        Numero di sottointervalli (deve essere pari).

    Restituisce
    -----------
    float
        Approssimazione di integrale_a^b f(x) dx.

    Raises
    ------
    ValueError
        Se n non e' pari.

    Note
    ----
    Errore teorico: O(h^4) dove h = (b-a)/n.
    Per f in C^4([a,b]):
        E_n = -(b-a)/180 * h^4 * f''''(xi)  per qualche xi in (a,b).

    Esempio
    -------
    >>> simpson(lambda x: x**2, 0, 1, 100)
    0.33333...
    """
    raise NotImplementedError("Da implementare nella prossima sessione")


def quadratura_adattiva(f: Callable[[float], float],
                        a: float,
                        b: float,
                        tol: float = 1e-8,
                        max_profondita: int = 50) -> Tuple[float, float]:
    """
    Quadratura adattiva basata su Simpson.

    Suddivide ricorsivamente l'intervallo [a,b] dove l'errore stimato
    (confrontando Simpson su n e su 2n sottointervalli) supera la
    tolleranza richiesta. Concentra lo sforzo computazionale dove la
    funzione e' piu' difficile da approssimare.

    Parametri
    ----------
    f : Callable[[float], float]
        Funzione integranda.
    a : float
        Estremo sinistro di integrazione.
    b : float
        Estremo destro di integrazione.
    tol : float
        Tolleranza sull'errore globale (default: 1e-8).
    max_profondita : int
        Profondita' massima di ricorsione (default: 50).

    Restituisce
    -----------
    Tuple[float, float]
        (approssimazione, stima_errore): il valore approssimato
        dell'integrale e una stima dell'errore commesso.

    Esempio
    -------
    >>> valore, errore = quadratura_adattiva(lambda x: x**2, 0, 1)
    >>> abs(valore - 1/3) < 1e-8
    True
    """
    raise NotImplementedError("Da implementare nella prossima sessione")


if __name__ == "__main__":
    # Test rapidi su integrali noti
    from utils import FUNZIONI_TEST_1D

    metodi = {
        "Punto medio": punto_medio,
        "Trapezi":     trapezi,
        "Simpson":     simpson,
    }

    print("=" * 60)
    print("TEST QUADRATURA 1D")
    print("=" * 60)

    for ft in FUNZIONI_TEST_1D:
        print(f"\n{ft['latex']}")
        print(f"  Valore esatto: {ft['esatto']:.10f}")
        for nome, metodo in metodi.items():
            try:
                risultato = metodo(ft["f"], ft["a"], ft["b"], n=100)
                errore = abs(risultato - ft["esatto"])
                print(f"  {nome:15s}: {risultato:.10f}  (errore: {errore:.2e})")
            except NotImplementedError:
                print(f"  {nome:15s}: NON IMPLEMENTATO")

    # Test quadratura adattiva
    print(f"\nQuadratura adattiva:")
    for ft in FUNZIONI_TEST_1D:
        try:
            risultato, err = quadratura_adattiva(ft["f"], ft["a"], ft["b"])
            errore = abs(risultato - ft["esatto"])
            print(f"  {ft['nome']:15s}: errore = {errore:.2e}")
        except NotImplementedError:
            print(f"  {ft['nome']:15s}: NON IMPLEMENTATO")
