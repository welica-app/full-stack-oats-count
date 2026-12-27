"""The number of bags that are left of one item."""

# The ? stands for the code of the item, such as OATS.
BAGS_LEFT = """
SELECT COALESCE(SUM(d.bags), 0) - COALESCE(SUM(o.bags), 0)
FROM items i
LEFT JOIN deliveries d ON d.item = i.code
LEFT JOIN outgoing o ON o.item = i.code
WHERE i.code = ?
GROUP BY i.code
"""


def bags_left(db, code):
    rows = db.execute(BAGS_LEFT, (code,)).fetchall()
    if len(rows) != 1:
        raise ValueError(f"The query gave {len(rows)} rows for {code}. The screen needs one row.")
    return rows[0][0]
