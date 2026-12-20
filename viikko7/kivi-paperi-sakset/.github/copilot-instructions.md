# Copilot instructions

## Project commands

- This is a **uv project**. Run the console application from its repository root with `uv run python src/index.py`.
- Start the Flask web interface on port `5001` with `uv run python src/web_app.py`.
- The project requires Python 3.14 or newer; `.python-version` pins the interpreter to 3.14.
- Install dependencies with `uv sync`; use `uv add <package>` for new runtime dependencies and `uv add --dev <package>` for development dependencies.
- Run the full test suite with `uv run pytest`.
- Run one test with `uv run pytest src/tests/test_web_app.py::test_player_vs_player_tie_updates_score`.
- Run the Robot Framework acceptance suite with `uv run robot tests`.
- Run one Robot test with `uv run robot --test "Player Moves Update Current Score" tests`.
- Robot tests start the Flask app with `FLASK_DEBUG=0` and send HTTP requests to port `5001`.
- A match ends in the shared `Tuomari` logic only after a player reaches at least 3 wins with at least a 2-win lead (for example 3–1 or 4–2). Web play is blocked after the match ends; use “Aloita uusi peli” to reset it.
- There are no configured lint or formatting commands.

## Architecture

This is a small console implementation of rock-paper-scissors:

- `src/index.py` owns the user-facing menu loop and exits when the menu selection does not match a supported game mode.
- `src/web_app.py` provides the Flask routes and a per-browser `WebPeli` game state. It reuses `Tuomari`, `Tekoaly`, and `TekoalyParannettu`; the web interface listens on port `5001`.
- `src/templates/index.html` contains the game-mode selector, move controls, previous-round display, and live score table.
- `src/peli_tehdas.py` is the simple factory. It maps menu selections to the player-vs-player, basic-AI, or memory-AI game class.
- `src/kivi_paperi_sakset.py` defines `KiviPaperiSakset`, the shared game loop. It reads the first player's move, obtains the second move through `_toisen_siirto`, records each round with `Tuomari`, and stops after a move outside `k`, `p`, or `s`.
- `src/kps_pelaaja_vs_pelaaja.py`, `src/kps_tekoaly.py`, and `src/kps_parempi_tekoaly.py` are subclasses that implement the second-player behavior and, where needed, AI setup.
- `src/tekoaly.py` cycles between basic moves. `src/tekoaly_parannettu.py` maintains a bounded move history and predicts the opponent's next move from repeated preceding moves.
- `src/tuomari.py` is stateful scorekeeping: it counts player wins and ties and formats the `Pelitilanne` output.
- `Tuomari.kirjaa_siirto` also appends each round to `kierroshistoria` with round number, both moves, and the round result. The web UI reverses this list for newest-first display and creates a fresh `Tuomari` for a new game.

## Repository-specific conventions

- **Reuse existing code; do not reimplement game logic.** Build on the existing classes and modules (`Tuomari`, `Tekoaly`, `TekoalyParannettu`, `KiviPaperiSakset`, and `peli_tehdas`) as much as possible. Do not duplicate rule evaluation, move validation, scorekeeping, or AI logic when extending the project (for example, when adding a web UI or new features).
- Keep module imports flat (for example `from tuomari import Tuomari`) and run code with `src` available on `sys.path`, as `index.py` currently does.
- Public and internal names are Finnish and should remain consistent with the existing terminology (`peli`, `pelaaja`, `siirto`, `tekoaly`, `tuomari`, `_ensimmaisen_siirto`, `_toisen_siirto`, and related names).
- Extend game behavior by subclassing `KiviPaperiSakset`; implement move setup in `_aloita_peli` when state is needed and implement `_toisen_siirto` for the second player. Keep `_onko_ok_siirto` as the shared input validation.
- The first move is always read from the player; for AI games, `_toisen_siirto(self, ensimmaisen_siirto)` receives that move before choosing and can update AI history afterward.
- Preserve `k`, `p`, and `s` as the only valid moves and preserve `Tuomari` message formatting unless the requested change explicitly affects output.