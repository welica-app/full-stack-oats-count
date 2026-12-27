-- The six items. place is the order on the screen.
CREATE TABLE items (code TEXT PRIMARY KEY, name TEXT, place INTEGER);
INSERT INTO items VALUES
    ('OATS', 'Oats', 1), ('BEANS', 'Beans', 2), ('SUGAR', 'Sugar', 3),
    ('RICE', 'Rice', 4), ('SALT', 'Salt', 5), ('LENTILS', 'Lentils', 6);

-- Bags that came in. One row is one item on one delivery.
CREATE TABLE deliveries (id TEXT PRIMARY KEY, day TEXT, item TEXT, bags INTEGER);

-- Bags that went out. One row is one item on one outgoing list.
CREATE TABLE outgoing (id TEXT PRIMARY KEY, day TEXT, item TEXT, bags INTEGER);
