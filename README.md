# Integrazione Numerica — Seminario

Progetto per il corso di **Istituzioni di Matematica II**, Sapienza Università di Roma.

**Argomento:** Metodi di integrazione numerica — dal Teorema Fondamentale del Calcolo al metodo Monte Carlo, con implementazione e confronto computazionale.

## Struttura del progetto

```
integrazione-numerica/
├── tesina/              ← Tesina in LaTeX (~20 pagine)
│   ├── main.tex
│   ├── capitoli/        ← Un file per capitolo
│   ├── figure/          ← Grafici generati dal codice
│   └── bibliografia.bib
├── codice/              ← Implementazione Python
│   ├── quadratura_1d.py
│   ├── quadratura_2d.py
│   ├── montecarlo.py
│   ├── confronto.py
│   ├── grafici.py
│   ├── utils.py
│   └── test/
├── discorso/            ← Materiale per l'esposizione orale
│   ├── scaletta.md
│   ├── note_relatore.md
│   └── domande_attese.md
└── requirements.txt
```

## Requisiti

```bash
pip install -r requirements.txt
```

## Compilazione tesina

```bash
cd tesina
pdflatex main.tex
bibtex main
pdflatex main.tex
pdflatex main.tex
```

## Esecuzione codice

```bash
cd codice
python confronto.py          # Esegue tutti i test e genera i grafici
python -m test.test_1d       # Test unitari quadratura 1D
python -m test.test_2d       # Test unitari quadratura 2D
python -m test.test_mc       # Test unitari Monte Carlo
```

## Autore

Andrea — Corso di Laurea in Filosofia e Intelligenza Artificiale, Sapienza.
