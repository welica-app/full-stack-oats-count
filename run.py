"""Every command of the project. Type: python3 run.py help"""
import csv
import re
import sqlite3
import sys
import unittest
import zipfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))
sys.dont_write_bytecode = True
for old in ("app", "stock", "database", "test_help", "test_mine"):  # read your files again on every run
    sys.modules.pop(old, None)

import app
from database import DATA, open_database

LATER = "part_3_open_after_part_2.zip"
PYTHON = "py" if sys.platform == "win32" else "python3"
HELP = """
python3 run.py web         show the screen in your browser. Ctrl+C stops it
python3 run.py screen      print the screen here
python3 run.py rows oats   print the rows of one item. Without a name: all rows
python3 run.py check       hold your count beside the screen
python3 run.py sql         run your query in look.sql
python3 run.py test        run your tests in test_mine.py
python3 run.py hint 1      show the next hint of a part
python3 run.py logbook 1   show one part of your logbook, for the box in the app
python3 run.py open 3      unpack the files of part 3
"""


def say(text):
    print(text.replace("python3 run.py", PYTHON + " run.py"))


def wednesday():
    return (DATA / "wednesday.sql").exists()


def table(names, rows):
    """Print rows below each other. Numbers stand on the right."""
    text = [["NULL" if value is None else str(value) for value in row] for row in rows]
    wide = [max(len(cell) for cell in column) for column in zip(names, *text)]
    number = [all(isinstance(value, (int, float)) for value in column) for column in zip(*rows)] or [False] * len(names)
    for row in [names, *text]:
        print("   ".join(c.rjust(w) if n else c.ljust(w) for c, w, n in zip(row, wide, number)).rstrip())


def web(port="8768"):
    from http.server import HTTPServer
    try:
        server = HTTPServer(("127.0.0.1", int(port)), app.Screen)
    except OSError:
        say(f"Another program uses the number {port}. Try: python3 run.py web 8778")
        return
    print(f"Open this address in your browser: http://127.0.0.1:{port}\nTo stop, press Ctrl+C here.", flush=True)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("Stopped.")
    server.server_close()


def screen():
    print("Bags in the storeroom,", "Wednesday 11 March" if wednesday() else "Tuesday 10 March")
    table(["item", "bags"], app.stock_list(open_database()))


def rows(item=""):
    db = open_database()
    known = [code for code, in db.execute("SELECT code FROM items ORDER BY place")]
    if item and item.upper() not in known:
        print("The items are:", ", ".join(known))
        return
    titles = {"deliveries": "Deliveries: bags that came in", "outgoing": "Outgoing lists: bags that went out"}
    lists = [name for name, in db.execute("SELECT name FROM sqlite_master WHERE type = 'table' ORDER BY rowid")]
    for name in lists[1:]:  # the first table holds the items
        found = db.execute(f"SELECT * FROM {name} WHERE item = ? OR ? = '' ORDER BY rowid", (item.upper(), item))
        names, found = [column[0] for column in found.description], found.fetchall()
        print("\n" + titles.get(name, name.capitalize()))
        table(names, found) if found else print("(no rows)")


def check():
    """Hold the learner's count beside the screen. It cannot know which of the two is right."""
    file = HERE / ("my_count_wednesday.csv" if wednesday() else "my_count.csv")
    if not file.exists():
        say(f"There is no file {file.name} in this folder.")
        return
    text = file.read_text(encoding="utf-8-sig").replace(";", ",")
    mine = {row[0].strip().lower(): row[1].strip() for row in csv.reader(text.splitlines()) if len(row) > 1}
    lines, count, same = [], {}, 0
    for name, bags in app.stock_list(open_database()):
        typed = mine.get(name.lower(), "")
        if re.fullmatch(r"-?\d+(\.0+)?", typed):
            count[name] = int(float(typed))
            same += count[name] == bags
            lines.append((name, count[name], bags, "agree" if count[name] == bags else "DIFFERENT"))
        else:
            lines.append((name, typed or "empty", bags, "not a whole number" if typed else "no count yet"))
    if not count:
        print(f"{file.name} is still empty. Count first, then type your numbers there and save the file.")
        return
    table(["item", "your count", "screen", ""], lines)
    print(f"\n{same} of {len(lines)} items agree.")
    if len(count) == len(lines):
        print(f"Your six counts together: {sum(count.values())} bags.")
    if same < len(lines):
        print("Where the two are different, either one can be wrong. The rows tell you which.")


def sql():
    db = open_database()
    db.execute("PRAGMA query_only = ON")
    answer = db.execute((HERE / "look.sql").read_text(encoding="utf-8-sig"))
    found = answer.fetchall()
    if not answer.description:
        print("There is no SELECT in look.sql.")
        return
    table([column[0] for column in answer.description], found)
    print(f"({len(found)} {'row' if len(found) == 1 else 'rows'})")


def test():
    result = unittest.TextTestRunner(verbosity=2, stream=sys.stdout).run(
        unittest.defaultTestLoader.loadTestsFromName("test_mine"))
    failed = {str(one) for one, _ in result.failures + result.errors}
    print(f"{result.testsRun - len(failed)} of {result.testsRun} passed")


def open_part_3():
    with zipfile.ZipFile(HERE / LATER) as later:
        for name in later.namelist():
            if not (HERE / name).exists():
                later.extract(name, HERE)
                print("new file:", name)
    print("Nothing of yours was changed. It is Wednesday now. Read message_wednesday.md.")


def hint(part):
    """Show the next hint of a part. Each part has three."""
    file = HERE / "hints" / f"part_{part}.txt"
    if not file.exists():
        print("Type the number of a part, 1 to 3. The hints of part 3 come with its files.")
        return
    hints = file.read_text(encoding="utf-8").strip().split("\n---\n")
    used = HERE / "hints_used.txt"
    seen = used.read_text(encoding="utf-8").split() if used.exists() else []
    number = min(seen.count(part) + 1, len(hints))
    print(f"Hint {number} of {len(hints)}\n{hints[number - 1]}")
    with open(used, "a", encoding="utf-8") as out:
        out.write(part + "\n")


def logbook(part):
    """Print one part of logbook.md, and count its characters."""
    text = (HERE / "logbook.md").read_text(encoding="utf-8-sig")
    found = re.search(rf"^## Part {part}\b.*?$(.*?)(?=^## Part |\Z)", text, re.M | re.S)
    if not found:
        print(f"There is no heading '## Part {part}' in logbook.md.")
        return
    body = found[1].strip()
    print(body)
    print(f"\n{len(body)} characters. The box in the app takes 3,000.")
    for head, rest in re.findall(r"^### (.+?)$(.*?)(?=^### |\Z)", body, re.M | re.S):
        if not rest.strip():
            print("Still empty:", head)


def main(words):
    command, value = (words + ["", ""])[:2]
    simple = {"screen": screen, "check": check, "sql": sql, "test": test}
    if command in simple:
        simple[command]()
    elif command == "web":
        web(value or "8768")
    elif command == "rows":
        rows(value)
    elif command == "hint" and value:
        hint(value)
    elif command == "logbook" and value:
        logbook(value)
    elif command == "open" and value == "3":
        open_part_3()
    else:
        say(HELP)


if __name__ == "__main__":
    try:
        main(sys.argv[1:])
    except (sqlite3.Error, sqlite3.Warning) as problem:
        print(f"The query cannot run: {problem}")
    except ValueError as problem:
        print(problem)
