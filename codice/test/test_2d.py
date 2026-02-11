"""
test_2d.py — Test di correttezza per i metodi di quadratura 2D.
"""

import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

import numpy as np
from quadratura_2d import trapezi_2d, simpson_2d, integrale_dominio_non_rettangolare
from utils import FUNZIONI_TEST_2D


def test_quadratura_2d():
    """Testa i metodi 2D su funzioni con valore esatto noto."""
    print("\n--- Quadratura 2D su dominio rettangolare ---")
    
    for ft in FUNZIONI_TEST_2D:
        print(f"\n  {ft['nome']}  (esatto = {ft['esatto']:.10f})")
        for nome, metodo in [("Trapezi 2D", trapezi_2d), ("Simpson 2D", simpson_2d)]:
            ris = metodo(ft["f"], ft["a1"], ft["b1"], ft["a2"], ft["b2"], n1=50)
            if ris is None:
                print(f"    SKIP  {nome}: non implementato")
            else:
                errore = abs(ris - ft["esatto"])
                ok = errore < 1e-4
                stato = "OK" if ok else "FAIL"
                print(f"    {stato:4s}  {nome:15s}  errore={errore:.2e}")


def test_dominio_disco():
    """Testa l'integrazione su disco unitario: area = π."""
    print("\n--- Dominio non rettangolare: disco unitario ---")
    ris = integrale_dominio_non_rettangolare(
        f=lambda x, y: 1.0,
        a=-1.0, b=1.0,
        y_inf=lambda x: -np.sqrt(np.maximum(1 - x**2, 0)),
        y_sup=lambda x:  np.sqrt(np.maximum(1 - x**2, 0)),
        n=200,
    )
    if ris is None:
        print("  SKIP: non implementato")
    else:
        errore = abs(ris - np.pi)
        ok = errore < 1e-2
        stato = "OK" if ok else "FAIL"
        print(f"  {stato:4s}  Area disco: {ris:.8f}  (errore: {errore:.2e})")


if __name__ == "__main__":
    print("=" * 60)
    print("TEST QUADRATURA 2D")
    print("=" * 60)
    
    test_quadratura_2d()
    test_dominio_disco()
