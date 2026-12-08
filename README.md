# Persian Terminal Fixer

A tiny Python tool that fixes Persian (Farsi) text rendering inside Termux.
It reshapes Arabic/Persian letters into their connected forms and applies the
Unicode BiDi algorithm so the output appears correctly right-to-left in a
left-to-right terminal.

Works on any Linux/Android terminal, but optimized for **Termux**.

---

## Table of Contents

1. Features
2. Requirements
3. Installation (Termux, from zero)
4. Usage
5. First Run
6. How It Works
7. Making It a Global Command
8. Updating
9. Uninstalling
10. Troubleshooting
11. Project Structure
12. License

---

## Features

- Auto-installs its own dependencies (`arabic-reshaper`, `python-bidi`) on first run.
- Three input modes: command-line argument, pipe (stdin), interactive prompt.
- No Persian characters inside the source code (avoids the very bug it fixes).
- Zero configuration.
- Pure Python, no compiled extensions.

---

## Requirements

- Termux (or any Linux with Python 3.8+)
- Internet connection (only for the first run, to install dependencies)
- Git (to clone the repository)
- Python 3.8 or newer

---

## Installation (Termux, from zero)

### 1. Update Termux packages

    pkg update && pkg upgrade -y

### 2. Install Python and Git

    pkg install python git -y

### 3. Clone the repository

    git clone https://github.com/<your-username>/persian-terminal-fixer.git
    cd persian-terminal-fixer

Replace `<your-username>` with the actual GitHub username or organization.

### 4. Verify Python

    python --version

You should see something like `Python 3.11.x`.

### 5. (Optional) Verify Git

    git --version

---

## Usage

The script is called `Persian.py`.

### Mode 1 — Command-line argument

    python Persian.py hello world

### Mode 2 — Pipe (stdin)

    echo "some text" | python Persian.py

Or chain it with any command:

    cat file.txt | python Persian.py

### Mode 3 — Interactive prompt

    python Persian.py

Then type or paste text and press Enter. Press `Ctrl+C` to exit.

---

## First Run

On the very first execution, the script checks for `arabic-reshaper` and
`python-bidi`. If they are missing, it runs:

    pip install arabic-reshaper python-bidi

automatically. You do not need to install them manually.

If auto-install fails (e.g., no internet), install them yourself:

    pip install arabic-reshaper python-bidi

then run the script again.

To check whether they are installed:

    pip show arabic-reshaper python-bidi

---

## How It Works

1. `arabic_reshaper.reshape()` converts isolated letters into their
   contextual (connected) forms.
2. `bidi.algorithm.get_display()` reorders the string so a left-to-right
   terminal renders it as right-to-left.
3. The result is printed normally.

This only fixes **display**. If you copy the output and paste it into a normal
text editor, the order may look reversed again — that is expected.

---

## Making It a Global Command

If you want to call it from anywhere as `persian`:

    chmod +x Persian.py
    mv Persian.py $PREFIX/bin/persian

Then:

    echo "some text" | persian

Or keep it in the project folder and create an alias in `~/.bashrc`:

    echo "alias persian='python ~/persian-terminal-fixer/Persian.py'" >> ~/.bashrc
    source ~/.bashrc

---

## Updating

    cd persian-terminal-fixer
    git pull

Dependencies rarely change, so no reinstall is needed in most cases.

If you moved the script to `$PREFIX/bin/persian`, update it manually:

    cp ~/persian-terminal-fixer/Persian.py $PREFIX/bin/persian

---

## Uninstalling

    rm -rf ~/persian-terminal-fixer

If you moved it to `$PREFIX/bin/persian`, also remove that file:

    rm -f $PREFIX/bin/persian

---

## Troubleshooting

| Problem | Fix |
|---|---|
| pip: command not found | pkg install python -y |
| git: command not found | pkg install git -y |
| Auto-install fails | Run pip install arabic-reshaper python-bidi manually |
| Output still looks wrong | Make sure you are piping/typing real Persian text, not already-broken text |
| Permission denied on persian | chmod +x $PREFIX/bin/persian |
| python: command not found | Use python3 instead, or pkg install python -y |
| Unicode errors | Ensure your terminal encoding is UTF-8 (echo $LANG) |

---

## Project Structure

    persian-terminal-fixer/
    ├── Persian.py
    ├── README.md
    └── LICENSE

---

## License

MIT
