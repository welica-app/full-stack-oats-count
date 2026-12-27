# Without an installation

You can also work in the browser, with JupyterLite. It is a free page that runs Python, and it needs no account.

1. Open https://jupyter.org/try-jupyter/lab/ and wait until it has loaded.
2. Drag the ZIP into the list of files on the left. Do not unpack it first.
3. Choose File, New, Notebook, and then the kernel Python (Pyodide).
4. Type these three lines into the first cell, and press Shift+Enter. If your ZIP has another name, use that name.

```
import zipfile
zipfile.ZipFile("full-stack-oats-count-main.zip").extractall()
%cd full-stack-oats-count-main
```

5. For each command, write `%run` in place of `python3`. The first one is `%run run.py test`. It must end with "1 of 1 passed".

- The command `web` does not work here. Use `%run run.py screen`.
- To change a file, open it with a double click in the list on the left. Save it with Ctrl+S.
- When you come back another day, do not run the first cell again. It would put the old files over your work. Run only this line: `%cd full-stack-oats-count-main`.
- The files stay in this browser only. At the end of each day, right click `logbook.md`, `stock.py`, `test_mine.py` and `my_count.csv`, and choose Download. In part 3, do the same with `my_count_wednesday.csv`.
