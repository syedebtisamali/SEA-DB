# SEA DB

SEA DB is a small Python multiplayer coordinate-sync demo. It includes a Flask backend, a terminal client, and an optional Pygame client for local experimentation.

![SEA DB screenshot](SEA%20DB.png)

## What’s in the repo

- `server/sea_db flask.py` runs the Flask server and stores the shared state in `server/db.txt`.
- `client/main.py` renders the current player positions in a terminal window.
- `client/bb5 pygame.py` is a graphical Pygame client.
- `main.py` is a simple requests-based client that talks to the hosted demo server.

## Requirements

- Python 3.10 or newer
- `Flask`
- `requests`
- `pygame` for the graphical client

## Quick start

Create a virtual environment and install the dependencies:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Start the Flask server:

```bash
python "server/sea_db flask.py"
```

Run the terminal client in a second shell:

```bash
python "client/main.py"
```

Run the Pygame client instead if you want a graphical window:

```bash
python "client/bb5 pygame.py"
```

Run the hosted-demo client from the project root:

```bash
python main.py
```

## Notes

- The server keeps its state in `server/db.txt`. If you want a fresh start, reset that file to a simple dictionary such as `{'A': [3, 3], 'B': [6, 6]}`.
- Some alternate files in `client/` and `server/` are experimental variants kept for reference.
- `curses` is used by one of the terminal experiments and comes from the Python standard library on Unix-like systems.

## Publishing on GitHub

Before publishing, make sure the repository includes the virtual-environment ignore rules, dependency list, and license file already provided here. Then push the repo as usual and add the README screenshot if you want a better project landing page.