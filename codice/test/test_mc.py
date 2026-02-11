"""
test_mc.py — Test di correttezza per i metodi Monte Carlo.
"""

import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

import numpy as np
from montecarlo import montecarlo_base, montecarlo_stratificato, montecarlo_hit_or_miss
from utils import FUNZIONI_TEST_1D, indicatrice_sfera, sfera_unitaria_volume


def test_mc_base_1d():
    """Monte Carlo base su integrali 1D noti."""
    print("\n--- MC base in 1D (n=500000) ---")
    for ft in FUNZIONI_TEST_1D[:3]:
        dominio = np.array([[ft["a"], ft["b"]]])
        f_1d = lambda x, _f=ft["f"]: _f(x[:, 0])
        ris = montecarlo_base(f_1d, dominio, n=500000, seed=42)
        if ris is None:
            print(f"  SKIP  {ft['nome']}: non implementato")
        else:
            errore = abs(ris["stima"] - ft["esatto"])
            # Con 500k punti, l'errore dovrebbe essere < 0.01
            ok = errore < 0.01
            stato = "OK" if ok else "FAIL"
            print(f"  {stato:4s}  {ft['nome']:15s}  stima={ris['stima']:.6f}  "
                  f"errore={errore:.4f}  err_std={ris['errore']:.4f}")


def test_mc_sfere():
    """Volume della sfera unitaria in dimensioni crescenti."""
    print("\n--- Volume sfera unitaria ---")
    for d in [2, 3, 5, 8]:
        dominio = np.array([[-1.0, 1.0]] * d)
        esatto = sfera_unitaria_volume(d)
        ris = montecarlo_base(indicatrice_sfera, dominio, n=500000, seed=42)
        if ris is None:
            print(f"  SKIP  d={d}: non implementato")
        else:
            errore_rel = abs(ris["stima"] - esatto) / esatto
            ok = errore_rel < 0.05  # 5% di errore relativo
            stato = "OK" if ok else "FAIL"
            print(f"  {stato:4s}  d={d:2d}  stima={ris['stima']:.4f}  "
                  f"esatto={esatto:.4f}  err_rel={errore_rel:.2%}")


def test_convergenza_mc():
    """Verifica che l'errore MC scali come O(1/√n)."""
    print("\n--- Convergenza MC: O(1/√n) ---")
    dominio = np.array([[0.0, np.pi]])
    f = lambda x: np.sin(x[:, 0])
    esatto = 2.0
    
    n_vals = [1000, 10000, 100000, 1000000]
    errori = []
    for n in n_vals:
        ris = montecarlo_base(f, dominio, n=n, seed=42)
        if ris is None:
            print("  SKIP: non implementato")
            return
        errori.append(abs(ris["stima"] - esatto))
    
    # Se O(1/√n), raddoppiando n l'errore si dimezza → rapporto ≈ √(n2/n1)
    for i in range(len(errori) - 1):
        rapporto_n = n_vals[i+1] / n_vals[i]
        rapporto_err = errori[i] / errori[i+1] if errori[i+1] > 0 else float("inf")
        print(f"  n={n_vals[i]:>8d} → {n_vals[i+1]:>8d}: "
              f"errore {errori[i]:.2e} → {errori[i+1]:.2e}  "
              f"rapporto={rapporto_err:.2f} (atteso ≈ {np.sqrt(rapporto_n):.2f})")


if __name__ == "__main__":
    print("=" * 60)
    print("TEST MONTE CARLO")
    print("=" * 60)
    
    test_mc_base_1d()
    test_mc_sfere()
    test_convergenza_mc()
