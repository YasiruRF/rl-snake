# Gemini-Powered AI Snake Game

A classic **Pygame** Snake game where an autonomous **Google Gemini** (`gemini-2.0-flash`) agent decides each move from the live board state (`x`, `y`, food coordinates, velocity, and snake body segments).

---

## Tech Stack

- **Language**: Python 3.10+
- **Game Engine**: `pygame`
- **AI Agent**: `google-generativeai`, `python-dotenv`

---

## Setup & Usage

1. Install dependencies:
   ```bash
   pip install pygame google-generativeai python-dotenv
   ```
2. Copy `.env.example` to `.env` and set your Gemini API key:
   ```bash
   cp .env.example .env
   ```
3. Run the game:
   ```bash
   python snake_game.py
   ```

---

## Project Structure

- `snake_game.py` — Entry point
- `logic.py` — Pygame loop, collision detection, and rendering
- `agent.py` — Gemini move-selection prompt & response parser
- `setup.py` — Game configuration and initialization helpers

---

## License

MIT License — see [LICENSE](LICENSE).
