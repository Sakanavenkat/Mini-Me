# Mini-Me

A simple desktop hydration reminder app built with Python and Tkinter.

## Features

- Displays an animated character reminder on your desktop
- Pops up every 30 minutes to remind you to drink water
- "Yes, I drank!" button resets the timer
- "Snooze (5m)" button delays the reminder by 5 minutes

## Requirements

- Python 3.8+
- Pillow (`pip install Pillow`)

## Usage

python3 main.py

Make sure `character.gif` is in the same folder as `main.py`.

## Files

- `main.py` — main application logic
- `character.gif` — animated character shown in the popup
- `convert.py` — utility script to convert a source video into `character.gif`
