"""
Suite di test con integrali noti per verificare la correttezza dei metodi.

Testa tutti i metodi di quadratura (1D, 2D, Monte Carlo) su integrali
il cui valore esatto e' noto analiticamente. Puo' essere eseguito come
script standalone:

    python test_integrali.py

oppure con pytest:

    pytest test_integrali.py -v
"""

import sys
import os
import numpy as np

# Aggiungi la cartella corrente al path per le importazioni locali
sys.path.insert(0, os.path.dirname(__file__))

from quadratura_1d import punto_medio, trapezi, simpson, quadratura_adattiva
from quadratura_2d import trapezi_2d, simpson_2d, integrale_dominio_non_rettangolare
from montecarlo import montecarlo_base, montecarlo_hit_or_miss


# ══════════════════════════════════════════
# Integrali noti per i test
# ══════════════════════════════════════════

INTEGRALI_1D = [
    {
        "nome": "x^2 su [0,1]",
        "f": lambda x: x**2,
        "a": 0.0, "b": 1.0,
        "esatto": 1.0 / 3.0,
    },
    {
        "nome": "sin(x) su [0, pi]",
        "f": lambda x: np.sin(x),
        "a": 0.0, "b": np.pi,
        "esatto": 2.0,
    },
    {
        "nome": "exp(x) su [0,1]",
        "f": lambda x: np.exp(x),
        "a": 0.0, "b": 1.0,
        "esatto": np.e - 1.0,
    },
    {
        "nome": "1/(1+x^2) su [0,1]",
        "f": lambda x: 1.0 / (1.0 + x**2),
        "a": 0.0, "b": 1.0,
        "esatto": np.pi / 4.0,
    },
    {
        "nome": "sqrt(x) su [0,1]",
        "f": lambda x: np.sqrt(x),
        "a": 0.0, "b": 1.0,
        "esatto": 2.0 / 3.0,
    },
]

INTEGRALI_2D = [
    {
        "nome": "x*y su [0,1]^2",
        "f": lambda x, y: x * y,
        "a1": 0.0, "b1": 1.0,
        "a2": 0.0, "b2": 1.0,
        "esatto": 0.25,
    },
    {
        "nome": "x^2+y^2 su [0,1]^2",
        "f": lambda x, y: x**2 + y**2,
        "a1": 0.0, "b1": 1.0,
        "a2": 0.0, "b2": 1.0,
        "esatto": 2.0 / 3.0,
    },
]


# ══════════════════════════════════════════
# Test quadratura 1D
# ══════════════════════════════════════════

def test_punto_medio_correttezza() -> bool:
    """Verifica punto medio su integrali noti con n=1000."""
    print("\n--- Punto medio (n=1000) ---")
    ok = True
    for caso in INTEGRALI_1D:
        try:
            ris = punto_medio(caso["f"], caso["a"], caso["b"], n=1000)
            err = abs(ris - caso["esatto"])
            stato = "OK" if err < 1e-4 else "FAIL"
            if stato == "FAIL":
                ok = False
            print(f"  {stato}  {caso['nome']:25s}  errore={err:.2e}")
        except NotImplementedError:
            print(f"  SKIP {caso['nome']:25s}  (non implementato)")
    return ok


def test_trapezi_correttezza() -> bool:
    """Verifica trapezi su integrali noti con n=1000."""
    print("\n--- Trapezi (n=1000) ---")
    ok = True
    for caso in INTEGRALI_1D:
        try:
            ris = trapezi(caso["f"], caso["a"], caso["b"], n=1000)
            err = abs(ris - caso["esatto"])
            stato = "OK" if err < 1e-4 else "FAIL"
            if stato == "FAIL":
                ok = False
            print(f"  {stato}  {caso['nome']:25s}  errore={err:.2e}")
        except NotImplementedError:
            print(f"  SKIP {caso['nome']:25s}  (non implementato)")
    return ok


def test_simpson_correttezza() -> bool:
    """Verifica Simpson su integrali noti con n=100."""
    print("\n--- Simpson (n=100) ---")
    ok = True
    for caso in INTEGRALI_1D:
        try:
            ris = simpson(caso["f"], caso["a"], caso["b"], n=100)
            err = abs(ris - caso["esatto"])
            stato = "OK" if err < 1e-6 else "FAIL"
            if stato == "FAIL":
                ok = False
            print(f"  {stato}  {caso['nome']:25s}  errore={err:.2e}")
        except NotImplementedError:
            print(f"  SKIP {caso['nome']:25s}  (non implementato)")
    return ok


def test_ordine_convergenza_trapezi() -> bool:
    """Verifica che trapezi converga con ordine 2."""
    print("\n--- Ordine convergenza trapezi ---")
    f = lambda x: np.sin(x)
    a, b, esatto = 0.0, np.pi, 2.0

    n_vals = [10, 20, 40, 80, 160]
    errori = []
    for n in n_vals:
        try:
            ris = trapezi(f, a, b, n)
            errori.append(abs(ris - esatto))
        except NotImplementedError:
            print("  SKIP  (non implementato)")
            return True

    # L'ordine e' log2(E_n / E_2n)
    ordini = [np.log2(errori[i] / errori[i + 1]) for i in range(len(errori) - 1)]
    ordine_medio = np.mean(ordini)
    ok = abs(ordine_medio - 2.0) < 0.3
    stato = "OK" if ok else "FAIL"
    print(f"  {stato}  ordine medio = {ordine_medio:.2f} (atteso: 2.0)")
    return ok


def test_ordine_convergenza_simpson() -> bool:
    """Verifica che Simpson converga con ordine 4."""
    print("\n--- Ordine convergenza Simpson ---")
    f = lambda x: np.sin(x)
    a, b, esatto = 0.0, np.pi, 2.0

    n_vals = [10, 20, 40, 80, 160]
    errori = []
    for n in n_vals:
        try:
            ris = simpson(f, a, b, n)
            errori.append(abs(ris - esatto))
        except NotImplementedError:
            print("  SKIP  (non implementato)")
            return True

    ordini = [np.log2(errori[i] / errori[i + 1]) for i in range(len(errori) - 1)]
    ordine_medio = np.mean(ordini)
    ok = abs(ordine_medio - 4.0) < 0.5
    stato = "OK" if ok else "FAIL"
    print(f"  {stato}  ordine medio = {ordine_medio:.2f} (atteso: 4.0)")
    return ok


def test_quadratura_adattiva() -> bool:
    """Verifica quadratura adattiva con tolleranza stretta."""
    print("\n--- Quadratura adattiva (tol=1e-10) ---")
    ok = True
    for caso in INTEGRALI_1D:
        try:
            ris, err_stima = quadratura_adattiva(caso["f"], caso["a"], caso["b"],
                                                  tol=1e-10)
            err = abs(ris - caso["esatto"])
            stato = "OK" if err < 1e-8 else "FAIL"
            if stato == "FAIL":
                ok = False
            print(f"  {stato}  {caso['nome']:25s}  errore={err:.2e}")
        except NotImplementedError:
            print(f"  SKIP {caso['nome']:25s}  (non implementato)")
    return ok


# ══════════════════════════════════════════
# Test quadratura 2D
# ══════════════════════════════════════════

def test_trapezi_2d_correttezza() -> bool:
    """Verifica trapezi 2D su integrali noti."""
    print("\n--- Trapezi 2D (n=50) ---")
    ok = True
    for caso in INTEGRALI_2D:
        try:
            ris = trapezi_2d(caso["f"], caso["a1"], caso["b1"],
                             caso["a2"], caso["b2"], n1=50)
            err = abs(ris - caso["esatto"])
            stato = "OK" if err < 1e-3 else "FAIL"
            if stato == "FAIL":
                ok = False
            print(f"  {stato}  {caso['nome']:25s}  errore={err:.2e}")
        except NotImplementedError:
            print(f"  SKIP {caso['nome']:25s}  (non implementato)")
    return ok


def test_simpson_2d_correttezza() -> bool:
    """Verifica Simpson 2D su integrali noti."""
    print("\n--- Simpson 2D (n=50) ---")
    ok = True
    for caso in INTEGRALI_2D:
        try:
            ris = simpson_2d(caso["f"], caso["a1"], caso["b1"],
                             caso["a2"], caso["b2"], n1=50)
            err = abs(ris - caso["esatto"])
            stato = "OK" if err < 1e-6 else "FAIL"
            if stato == "FAIL":
                ok = False
            print(f"  {stato}  {caso['nome']:25s}  errore={err:.2e}")
        except NotImplementedError:
            print(f"  SKIP {caso['nome']:25s}  (non implementato)")
    return ok


# ══════════════════════════════════════════
# Test Monte Carlo
# ══════════════════════════════════════════

def test_montecarlo_base_1d() -> bool:
    """Verifica MC base su integrali 1D noti."""
    print("\n--- Monte Carlo base 1D (n=100000) ---")
    ok = True
    for caso in INTEGRALI_1D[:3]:
        dominio = np.array([[caso["a"], caso["b"]]])
        f_1d = lambda x, _f=caso["f"]: _f(x[:, 0])
        try:
            ris = montecarlo_base(f_1d, dominio, n=100000, seed=42)
            err = abs(ris["stima"] - caso["esatto"])
            # MC ha errore O(1/sqrt(n)) ~ 0.003, usiamo tolleranza 0.02
            stato = "OK" if err < 0.02 else "FAIL"
            if stato == "FAIL":
                ok = False
            print(f"  {stato}  {caso['nome']:25s}  errore={err:.4f}  "
                  f"err_std={ris['errore']:.4f}")
        except NotImplementedError:
            print(f"  SKIP {caso['nome']:25s}  (non implementato)")
    return ok


def test_montecarlo_hit_or_miss_sin() -> bool:
    """Verifica hit-or-miss su sin(x) in [0, pi]."""
    print("\n--- Hit-or-miss sin(x) (n=50000) ---")
    try:
        ris = montecarlo_hit_or_miss(np.sin, (0, np.pi), 1.0, 50000, seed=42)
        err = abs(ris["stima"] - 2.0)
        stato = "OK" if err < 0.05 else "FAIL"
        print(f"  {stato}  stima={ris['stima']:.4f}  errore={err:.4f}  "
              f"rapporto={ris['rapporto']:.3f}")
        return stato == "OK"
    except NotImplementedError:
        print("  SKIP  (non implementato)")
        return True


# ══════════════════════════════════════════
# Esecuzione
# ══════════════════════════════════════════

if __name__ == "__main__":
    print("=" * 60)
    print("SUITE DI TEST — INTEGRALI NOTI")
    print("=" * 60)

    risultati = []

    # Test 1D
    risultati.append(("Punto medio", test_punto_medio_correttezza()))
    risultati.append(("Trapezi", test_trapezi_correttezza()))
    risultati.append(("Simpson", test_simpson_correttezza()))
    risultati.append(("Ordine trapezi", test_ordine_convergenza_trapezi()))
    risultati.append(("Ordine Simpson", test_ordine_convergenza_simpson()))
    risultati.append(("Adattiva", test_quadratura_adattiva()))

    # Test 2D
    risultati.append(("Trapezi 2D", test_trapezi_2d_correttezza()))
    risultati.append(("Simpson 2D", test_simpson_2d_correttezza()))

    # Test Monte Carlo
    risultati.append(("MC base 1D", test_montecarlo_base_1d()))
    risultati.append(("MC hit-or-miss", test_montecarlo_hit_or_miss_sin()))

    # Riepilogo
    print("\n" + "=" * 60)
    print("RIEPILOGO")
    print("=" * 60)
    tutti_ok = True
    for nome, esito in risultati:
        stato = "OK" if esito else "FAIL"
        if not esito:
            tutti_ok = False
        print(f"  {stato:4s}  {nome}")

    if tutti_ok:
        print("\nTutti i test superati.")
    else:
        print("\nAlcuni test FALLITI.")
        sys.exit(1)
