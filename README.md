# The storeroom screen

## Set up

1. Unpack the ZIP into a folder of its own.
2. Open the folder in a text editor for code. Visual Studio Code is free: choose File, Open Folder, then Terminal, New Terminal.
3. Type `python3 --version`. You need 3.9 or newer. It is free on python.org. On Windows, type `py` in place of `python3`, always.
4. Type `python3 run.py test`. It must end with "1 of 1 passed". You are ready.

No installation possible? See `browser.md`.

## The commands

| Command | What it does |
|---|---|
| `python3 run.py web` | shows the screen in your browser. Ctrl+C stops it. After a change in `stock.py`, start it again |
| `python3 run.py screen` | prints the same numbers here |
| `python3 run.py rows oats` | prints the rows of one item. Without a name: all rows |
| `python3 run.py check` | holds your count beside the screen |
| `python3 run.py sql` | runs your query in `look.sql` |
| `python3 run.py test` | runs your tests in `test_mine.py` |
| `python3 run.py hint 1` | shows the next hint of a part |
| `python3 run.py logbook 1` | shows a part of your logbook for the app |
| `python3 run.py open 3` | unpacks the files of part 3 |

The database is made new on every run, so you cannot break the lists. The food pantry and its people are made up.
