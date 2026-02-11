"""
quadratura_1d.py — Metodi di quadratura numerica in una dimensione.

Implementa:
- Regola del punto medio (rettangoli)
- Regola dei trapezi composita
- Regola di Simpson composita
- Quadratura adattiva (basata su Simpson)

Ogni funzione accetta:
    f : callable      — funzione integranda f(x)
    a, b : float      — estremi di integrazione
    n : int           — numero di sottointervalli

e restituisce il valore approssimato dell'integrale.
"""

import numpy as np


def punto_medio(f, a, b, n):
    """
    Regola del punto medio composita (rettangoli).
    
    Approssima ∫_a^b f(x) dx usando n rettangoli centrati.
    Errore: O(h²) dove h = (b-a)/n.
    
    Parametri
    ---------
    f : callable
        Funzione integranda.
    a, b : float
        Estremi di integrazione.
    n : int
        Numero di sottointervalli.
    
    Restituisce
    -----------
    float
        Approssimazione dell'integrale.
    """
    # TODO: implementare
    pass


def trapezi(f, a, b, n):
    """
    Regola dei trapezi composita.
    
    Approssima ∫_a^b f(x) dx usando n trapezi.
    Errore: O(h²) dove h = (b-a)/n.
    
    Parametri
    ---------
    f : callable
        Funzione integranda.
    a, b : float
        Estremi di integrazione.
    n : int
        Numero di sottointervalli.
    
    Restituisce
    -----------
    float
        Approssimazione dell'integrale.
    """
    # TODO: implementare
    pass


def simpson(f, a, b, n):
    """
    Regola di Simpson composita.
    
    Approssima ∫_a^b f(x) dx usando n sottointervalli (n deve essere pari).
    Errore: O(h⁴) dove h = (b-a)/n.
    
    Parametri
    ---------
    f : callable
        Funzione integranda.
    a, b : float
        Estremi di integrazione.
    n : int
        Numero di sottointervalli (deve essere pari).
    
    Restituisce
    -----------
    float
        Approssimazione dell'integrale.
    
    Raises
    ------
    ValueError
        Se n non è pari.
    """
    # TODO: implementare
    pass


def quadratura_adattiva(f, a, b, tol=1e-8, max_profondita=50):
    """
    Quadratura adattiva basata su Simpson.
    
    Suddivide ricorsivamente l'intervallo dove l'errore stimato
    è maggiore della tolleranza richiesta.
    
    Parametri
    ---------
    f : callable
        Funzione integranda.
    a, b : float
        Estremi di integrazione.
    tol : float
        Tolleranza sull'errore (default: 1e-8).
    max_profondita : int
        Profondità massima di ricorsione (default: 50).
    
    Restituisce
    -----------
    float
        Approssimazione dell'integrale.
    """
    # TODO: implementare
    pass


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
            risultato = metodo(ft["f"], ft["a"], ft["b"], n=100)
            if risultato is not None:
                errore = abs(risultato - ft["esatto"])
                print(f"  {nome:15s}: {risultato:.10f}  (errore: {errore:.2e})")
            else:
                print(f"  {nome:15s}: NON IMPLEMENTATO")
    
    # Test quadratura adattiva
    print(f"\nQuadratura adattiva:")
    for ft in FUNZIONI_TEST_1D:
        risultato = quadratura_adattiva(ft["f"], ft["a"], ft["b"])
        if risultato is not None:
            errore = abs(risultato - ft["esatto"])
            print(f"  {ft['nome']:15s}: errore = {errore:.2e}")
        else:
            print(f"  {ft['nome']:15s}: NON IMPLEMENTATO")
