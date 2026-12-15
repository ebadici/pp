# Documentație — Tema de parcurs

## 1. Prerequisites & Run

### Ce trebuie instalat
Pentru a rula soluția este nevoie de **Python 3** și de următoarele module/pachete:
- `pandas` — citirea și selecția datelor din `data.csv`
- `matplotlib` — generarea și afișarea graficelor
- `pytest` — rularea testelor unitare din `test_manager.py`

Pe **CachyOS** (în shell-ul **fish**), mediul virtual și pachetele se configurează astfel:
```fish
cd /home/emil/dev/pp
python -m venv .venv
source .venv/bin/activate.fish
pip install pandas matplotlib pytest
