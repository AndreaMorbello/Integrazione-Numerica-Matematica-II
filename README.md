# Integrazione Numerica — Seminario

Progetto per il corso di **Istituzioni di Matematica II**, Sapienza Universita' di Roma.

**Argomento:** Metodi di integrazione numerica — dal Teorema Fondamentale del Calcolo al metodo Monte Carlo, con implementazione e confronto computazionale.

## Struttura del progetto

```
integrazione-numerica/
├── tesina/                <- Tesina in LaTeX (~20 pagine)
│   ├── main.tex           <- Documento principale
│   ├── capitoli/          <- Un file per capitolo (8 capitoli)
│   ├── figure/            <- Grafici generati dal codice
│   └── bibliografia.bib   <- Riferimenti bibliografici (10 fonti)
├── codice/                <- Implementazione Python
│   ├── quadratura_1d.py   <- Punto medio, trapezi, Simpson, adattiva
│   ├── quadratura_2d.py   <- Prodotto tensoriale 2D
│   ├── montecarlo.py      <- MC base, stratificato, hit-or-miss
│   ├── confronto.py       <- Esperimenti e grafici
│   ├── grafici.py         <- Generazione figure per la tesina
│   ├── utils.py           <- Funzioni test e utilità condivise
│   ├── test_integrali.py  <- Suite di test su integrali noti
│   ├── README.md          <- Istruzioni per il codice
│   └── test/              <- Test unitari per modulo
├── discorso/              <- Materiale per l'esposizione orale
│   ├── scaletta.md
│   ├── note_relatore.md
│   └── domande_attese.md
└── requirements.txt       <- numpy, matplotlib, scipy
```

## Requisiti

Python 3.9+ con le seguenti dipendenze:

```bash
pip install -r requirements.txt
```

Per la compilazione della tesina serve una distribuzione LaTeX con `biber`
(ad esempio TeX Live o MiKTeX).

## Compilazione tesina

```bash
cd tesina
pdflatex main.tex
biber main
pdflatex main.tex
pdflatex main.tex
```

## Esecuzione codice

```bash
cd codice
python test_integrali.py       # Suite di test su integrali noti
python confronto.py            # Esperimenti di confronto e grafici
python -m test.test_1d         # Test unitari quadratura 1D
python -m test.test_2d         # Test unitari quadratura 2D
python -m test.test_mc         # Test unitari Monte Carlo
```

## Autore

Andrea — Corso di Laurea in Filosofia e Intelligenza Artificiale, Sapienza.
