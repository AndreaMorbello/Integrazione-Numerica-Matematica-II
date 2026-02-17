# Codice — Integrazione Numerica

Implementazione in Python dei metodi di integrazione numerica discussi nella tesina.

## Struttura

| File | Descrizione |
|------|-------------|
| `quadratura_1d.py` | Metodi 1D: punto medio, trapezi, Simpson, adattiva |
| `quadratura_2d.py` | Metodi 2D: prodotto tensoriale (trapezi, Simpson) |
| `montecarlo.py` | Monte Carlo: base, stratificato, hit-or-miss |
| `confronto.py` | Esperimenti di confronto e generazione grafici |
| `grafici.py` | Funzioni per la creazione dei grafici della tesina |
| `utils.py` | Funzioni test, costanti, configurazione grafica |
| `test_integrali.py` | Suite di test su integrali noti |
| `test/` | Test unitari per ciascun modulo |

## Requisiti

```bash
pip install -r ../requirements.txt
```

Richiede Python 3.9+ con `numpy`, `matplotlib` e `scipy`.

## Esecuzione

```bash
# Test su integrali noti (tutti i metodi)
python test_integrali.py

# Test unitari per modulo
python -m test.test_1d
python -m test.test_2d
python -m test.test_mc

# Esperimenti di confronto e generazione grafici
python confronto.py

# Test rapido di un singolo modulo
python quadratura_1d.py
python montecarlo.py
```

I grafici generati vengono salvati in `../tesina/figure/`.
