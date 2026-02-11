"""
quadratura_2d.py — Metodi di quadratura numerica in due dimensioni.

Implementa:
- Prodotto tensoriale con trapezi
- Prodotto tensoriale con Simpson
- Integrazione su domini non rettangolari

Ogni funzione accetta:
    f : callable          — funzione integranda f(x, y)
    dominio : dict/tuple  — descrizione del dominio di integrazione
    n : int               — numero di punti per dimensione
"""

import numpy as np


def trapezi_2d(f, a1, b1, a2, b2, n1, n2=None):
    """
    Regola dei trapezi composita in 2D (prodotto tensoriale).
    
    Approssima ∫∫ f(x,y) dx dy su [a1,b1] × [a2,b2].
    
    Parametri
    ---------
    f : callable
        Funzione integranda f(x, y).
    a1, b1 : float
        Estremi in x.
    a2, b2 : float
        Estremi in y.
    n1 : int
        Numero di sottointervalli in x.
    n2 : int, opzionale
        Numero di sottointervalli in y (default: n1).
    
    Restituisce
    -----------
    float
        Approssimazione dell'integrale doppio.
    """
    # TODO: implementare
    pass


def simpson_2d(f, a1, b1, a2, b2, n1, n2=None):
    """
    Regola di Simpson composita in 2D (prodotto tensoriale).
    
    Parametri
    ---------
    f : callable
        Funzione integranda f(x, y).
    a1, b1 : float
        Estremi in x.
    a2, b2 : float
        Estremi in y.
    n1 : int
        Numero di sottointervalli in x (deve essere pari).
    n2 : int, opzionale
        Numero di sottointervalli in y (default: n1, deve essere pari).
    
    Restituisce
    -----------
    float
        Approssimazione dell'integrale doppio.
    """
    # TODO: implementare
    pass


def integrale_dominio_non_rettangolare(f, a, b, y_inf, y_sup, n, metodo="simpson"):
    """
    Integrazione su un dominio non rettangolare:
        ∫_a^b ∫_{y_inf(x)}^{y_sup(x)} f(x, y) dy dx
    
    Parametri
    ---------
    f : callable
        Funzione integranda f(x, y).
    a, b : float
        Estremi in x.
    y_inf, y_sup : callable
        Funzioni che definiscono i limiti in y: y_inf(x), y_sup(x).
    n : int
        Numero di punti per dimensione.
    metodo : str
        "trapezi" o "simpson" (default: "simpson").
    
    Restituisce
    -----------
    float
        Approssimazione dell'integrale.
    """
    # TODO: implementare
    pass


if __name__ == "__main__":
    from utils import FUNZIONI_TEST_2D
    
    print("=" * 60)
    print("TEST QUADRATURA 2D")
    print("=" * 60)
    
    for ft in FUNZIONI_TEST_2D:
        print(f"\n{ft['latex']}")
        print(f"  Valore esatto: {ft['esatto']:.10f}")
        
        for nome, metodo in [("Trapezi 2D", trapezi_2d), ("Simpson 2D", simpson_2d)]:
            risultato = metodo(ft["f"], ft["a1"], ft["b1"], ft["a2"], ft["b2"], n1=50)
            if risultato is not None:
                errore = abs(risultato - ft["esatto"])
                print(f"  {nome:15s}: {risultato:.10f}  (errore: {errore:.2e})")
            else:
                print(f"  {nome:15s}: NON IMPLEMENTATO")
    
    # Test dominio non rettangolare: disco unitario
    # ∫∫_{x²+y²≤1} 1 dA = π
    print(f"\nDisco unitario (area = π):")
    risultato = integrale_dominio_non_rettangolare(
        f=lambda x, y: 1.0,
        a=-1.0, b=1.0,
        y_inf=lambda x: -np.sqrt(1 - x**2),
        y_sup=lambda x:  np.sqrt(1 - x**2),
        n=100,
    )
    if risultato is not None:
        print(f"  Risultato: {risultato:.10f}  (errore: {abs(risultato - np.pi):.2e})")
    else:
        print(f"  NON IMPLEMENTATO")
