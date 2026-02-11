"""
test_1d.py — Test di correttezza per i metodi di quadratura 1D.
"""

import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

import numpy as np
from quadratura_1d import punto_medio, trapezi, simpson, quadratura_adattiva
from utils import FUNZIONI_TEST_1D


def test_metodo(nome, metodo, n=1000, tol=1e-4):
    """Testa un metodo su tutte le funzioni test."""
    print(f"\n--- {nome} (n={n}, tol={tol}) ---")
    tutti_ok = True
    for ft in FUNZIONI_TEST_1D:
        risultato = metodo(ft["f"], ft["a"], ft["b"], n)
        if risultato is None:
            print(f"  SKIP  {ft['nome']}: non implementato")
            continue
        errore = abs(risultato - ft["esatto"])
        ok = errore < tol
        stato = "OK" if ok else "FAIL"
        print(f"  {stato:4s}  {ft['nome']:15s}  errore={errore:.2e}")
        if not ok:
            tutti_ok = False
    return tutti_ok


def test_ordine_convergenza():
    """Verifica che l'ordine di convergenza sia quello atteso."""
    print("\n--- Ordine di convergenza ---")
    f = lambda x: np.sin(x)
    a, b = 0.0, np.pi
    esatto = 2.0
    
    for nome, metodo, ordine_atteso in [
        ("Trapezi", trapezi, 2),
        ("Simpson", simpson, 4),
    ]:
        n_vals = [10, 20, 40, 80]
        errori = []
        for n in n_vals:
            ris = metodo(f, a, b, n)
            if ris is None:
                print(f"  SKIP  {nome}: non implementato")
                break
            errori.append(abs(ris - esatto))
        else:
            # Stima l'ordine dal rapporto degli errori
            rapporti = [errori[i] / errori[i+1] for i in range(len(errori)-1)]
            ordini = [np.log2(r) for r in rapporti]
            ordine_medio = np.mean(ordini)
            ok = abs(ordine_medio - ordine_atteso) < 0.5
            stato = "OK" if ok else "FAIL"
            print(f"  {stato:4s}  {nome}: ordine medio = {ordine_medio:.2f} "
                  f"(atteso: {ordine_atteso})")


if __name__ == "__main__":
    print("=" * 60)
    print("TEST QUADRATURA 1D")
    print("=" * 60)
    
    test_metodo("Punto medio", punto_medio)
    test_metodo("Trapezi", trapezi)
    test_metodo("Simpson", simpson)
    test_ordine_convergenza()
    
    # Test quadratura adattiva
    print("\n--- Quadratura adattiva ---")
    for ft in FUNZIONI_TEST_1D:
        ris = quadratura_adattiva(ft["f"], ft["a"], ft["b"], tol=1e-10)
        if ris is None:
            print(f"  SKIP  {ft['nome']}: non implementato")
        else:
            errore = abs(ris - ft["esatto"])
            ok = errore < 1e-8
            stato = "OK" if ok else "FAIL"
            print(f"  {stato:4s}  {ft['nome']:15s}  errore={errore:.2e}")
