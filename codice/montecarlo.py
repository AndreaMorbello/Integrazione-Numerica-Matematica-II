"""
montecarlo.py — Integrazione Monte Carlo in dimensione generica.

Implementa:
- Monte Carlo base (campionamento uniforme)
- Campionamento stratificato
- (Opzionale) Importance sampling

Ogni funzione è generica in d dimensioni.
"""

import numpy as np


def montecarlo_base(f, dominio, n, seed=None):
    """
    Integrazione Monte Carlo base con campionamento uniforme.
    
    Stima ∫_D f(x) dx generando n punti uniformi nel dominio.
    
    Parametri
    ---------
    f : callable
        Funzione integranda f(x). Accetta un array di forma (n, d)
        e restituisce un array di forma (n,).
    dominio : array-like di forma (d, 2)
        Ogni riga [a_i, b_i] definisce gli estremi nella dimensione i.
        Esempio 2D: [[0, 1], [0, 1]] per il quadrato unitario.
    n : int
        Numero di punti campionati.
    seed : int, opzionale
        Seme per riproducibilità.
    
    Restituisce
    -----------
    dict con chiavi:
        "stima":    float — valore stimato dell'integrale
        "errore":   float — stima dell'errore standard
        "punti":    ndarray (n, d) — punti campionati (per visualizzazione)
        "valori":   ndarray (n,) — valori f(x_i)
    """
    # TODO: implementare
    pass


def montecarlo_stratificato(f, dominio, n_per_strato, strati_per_dim=None, seed=None):
    """
    Integrazione Monte Carlo con campionamento stratificato.
    
    Divide il dominio in strati (celle uniformi) e campiona
    un numero fisso di punti per strato.
    
    Parametri
    ---------
    f : callable
        Funzione integranda.
    dominio : array-like di forma (d, 2)
        Estremi del dominio.
    n_per_strato : int
        Punti per ciascuno strato.
    strati_per_dim : int, opzionale
        Numero di strati per dimensione (default: automatico).
    seed : int, opzionale
        Seme per riproducibilità.
    
    Restituisce
    -----------
    dict con chiavi:
        "stima":    float
        "errore":   float
        "n_totale": int — numero totale di punti usati
    """
    # TODO: implementare
    pass


def montecarlo_hit_or_miss(f, dominio, f_max, n, seed=None):
    """
    Metodo hit-or-miss (accettazione-rifiuto) per visualizzazione.
    
    Utile per illustrare l'idea geometrica del Monte Carlo:
    conta quanti punti casuali cadono sotto la curva.
    
    Parametri
    ---------
    f : callable
        Funzione integranda (deve essere non-negativa).
    dominio : tuple (a, b)
        Estremi in x (solo 1D).
    f_max : float
        Limite superiore di f sull'intervallo.
    n : int
        Numero di punti.
    seed : int, opzionale
        Seme per riproducibilità.
    
    Restituisce
    -----------
    dict con chiavi:
        "stima":     float
        "punti_dentro": ndarray — punti sotto la curva
        "punti_fuori":  ndarray — punti sopra la curva
        "rapporto":  float — frazione di punti accettati
    """
    # TODO: implementare
    pass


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
        risultato = montecarlo_base(f_1d, dominio, n=100000, seed=42)
        if risultato is not None:
            errore = abs(risultato["stima"] - ft["esatto"])
            print(f"  {ft['nome']:15s}: stima = {risultato['stima']:.6f}, "
                  f"errore = {errore:.2e}, err_std = {risultato['errore']:.2e}")
        else:
            print(f"  {ft['nome']:15s}: NON IMPLEMENTATO")
    
    # Test alta dimensione: volume sfera unitaria
    print("\n--- Volume sfera unitaria (MC base) ---")
    for d in [2, 3, 5, 10]:
        dominio = np.array([[-1.0, 1.0]] * d)
        esatto = sfera_unitaria_volume(d)
        risultato = montecarlo_base(indicatrice_sfera, dominio, n=500000, seed=42)
        if risultato is not None:
            errore = abs(risultato["stima"] - esatto)
            print(f"  d={d:2d}: stima = {risultato['stima']:.6f}, "
                  f"esatto = {esatto:.6f}, errore = {errore:.2e}")
        else:
            print(f"  d={d:2d}: NON IMPLEMENTATO")
