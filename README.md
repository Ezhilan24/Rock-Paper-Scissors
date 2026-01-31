# Rock Paper Scissors (rps_game)

Simple Rock-Paper-Scissors game implemented as a small Python package.

Getting started

- Run the CLI:

```powershell
python app.py
```

- Use programmatically:

```python
from rps_game import RPSGame
g = RPSGame()
print(g.play('rock'))  # ('🪨', '📄', 'computer')
```

Running tests

```powershell
python -m unittest tests.test_rps_game -v
```

Package structure

- `app.py` — simple CLI that uses the package
- `rps_game/` — package
  - `interface.py` — core helpers (normalize, determine, etc.)
  - `game.py` — `RPSGame` class wrapper
- `tests/` — unit tests

Notes

- You can input either emoji (🪨, 📄, ✂️) or words (`rock`, `paper`, `scissors`) or shortcuts (`r`,`p`,`s`) at the prompt.
- The legacy file `rps_interface.py` was kept earlier for edits; it is safe to remove.
