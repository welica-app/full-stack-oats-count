-- stock.py first joins the rows of the lists, and then adds them up.
-- This query stops before the adding, so that you see the joined rows.
-- Each line that it prints is one joined row. NULL means that there is nothing.
-- The example shows sugar. Change the last line to see another item.
SELECT d.id AS delivery, d.bags AS came_in, o.id AS outgoing, o.bags AS went_out
FROM items i
LEFT JOIN deliveries d ON d.item = i.code
LEFT JOIN outgoing o ON o.item = i.code
WHERE i.code = 'SUGAR';
