"""The screen on the storeroom wall: one line for each item, with the bags that are left."""
import sqlite3
from http.server import BaseHTTPRequestHandler

from database import open_database
from stock import bags_left


def stock_list(db):
    """Return the name of each item and the number for the screen."""
    items = db.execute("SELECT code, name FROM items ORDER BY place").fetchall()
    return [(name, bags_left(db, code)) for code, name in items]


def stock_page(db):
    """Turn the list into a small web page."""
    lines = "".join(f"<tr><td>{name}</td><td>{bags}</td></tr>" for name, bags in stock_list(db))
    return PAGE.replace("LINES", lines)


class Screen(BaseHTTPRequestHandler):
    def do_GET(self):
        """The browser asks for the page, and gets it."""
        db = open_database()
        try:
            status, text = 200, stock_page(db)
        except (sqlite3.Error, ValueError) as problem:
            status, text = 500, f"The screen has no number to show. {problem}"
        db.close()
        self.send_response(status)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.end_headers()
        self.wfile.write(text.encode("utf-8"))

    def log_message(self, *words):
        """Keep the terminal quiet."""


PAGE = """<!doctype html><title>Storeroom</title>
<style>body{font:28px system-ui;max-width:560px;margin:40px auto;padding:0 20px;color:#222}
table{width:100%;border-collapse:collapse}td{padding:12px 4px;border-bottom:1px solid #ccc}
td+td{text-align:right;font-weight:700}</style>
<h1>Bags in the storeroom</h1><table>LINES</table>"""
