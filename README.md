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
```
