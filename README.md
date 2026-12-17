# Snake Survivor

Rozszerzona gra Snake (plansza 12×12) jako środowisko uczenia ze wzmocnieniem w standardzie Gymnasium.
Projekt na przedmiot „Uczenie się ze wzmocnieniem”.

## Uruchomienie

```
python -m venv .venv
.venv\Scripts\activate
python -m pip install -r requirements.txt
python -m src.play
```

Sterowanie w `src.play`: strzałki. Opcje: `--debug` (obserwacja i nagroda w każdym kroku), `--shaping` (reward shaping), `--level N` (poziom curriculum). Polecenia uruchamiamy z katalogu głównego repozytorium.

## Q-learning

```
python -m experiments.train_q_learning [--episodes 5000] [--level 1] [--shaping] [--seed 0]
python -m experiments.watch_q_learning results\q_learning_level1_seed0\q_table.npy
```

Trening zapisuje do `results/q_learning_level{L}[_shaping]_seed{S}/`: Q-tablicę (`q_table.npy`),
historię epizodów (`history.csv`) i krzywą uczenia (`learning_curve.png`).

## Struktura

```
src/
  config.py    stałe środowiska
  board.py     plansza
  snake.py     wąż i jego ruch
  fruits.py    typy owoców, losowanie i czas życia bonusu
  observation.py  reprezentacja A (kompaktowa, 432 stany)
  reward.py    funkcja nagrody i reward shaping
  env.py       środowisko SnakeEnv (reset, step, render)
  renderer.py  wizualizacja pygame
  play.py      ręczna gra
  agents/q_learning.py  agent Q-learning (Q-tablica 432 x 3)
experiments/
  train_q_learning.py   trening i zapis wyników
  watch_q_learning.py   podgląd wytrenowanego agenta
results/       wyniki eksperymentów
```
