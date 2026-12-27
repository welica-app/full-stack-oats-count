# Three pieces of SQL

The examples come from a library. Each member has a code. Each row in `loans` says how many books a member took home on one day.

**members**

| code | name |
|---|---|
| M1 | Amara |
| M2 | Jonas |
| M3 | Yuki |

**loans**

| id | member | books |
|---|---|---|
| L1 | M1 | 3 |
| L2 | M2 | 2 |
| L3 | M1 | 1 |

## 1. SUM adds up

```sql
SELECT SUM(books) FROM loans WHERE member = 'M1';
```

This gives 4, because Amara has two rows, with 3 books and 1 book.

## 2. COALESCE puts a number where there is none

Yuki has no rows in `loans`. For her, `SUM(books)` gives NULL. NULL means that there is nothing, and it is not the same as 0. If you calculate with NULL, the result is NULL again.

```sql
SELECT COALESCE(SUM(books), 0) FROM loans WHERE member = 'M3';
```

`COALESCE(a, b)` gives a. If a is NULL, it gives b. So this query gives 0.

## 3. A small query can stand inside a big one

Now we want every name, with the books beside it. The big query goes through the members, one by one. For each member, the small query in brackets adds up that member's loans.

```sql
SELECT m.name,
       (SELECT COALESCE(SUM(l.books), 0)
        FROM loans l
        WHERE l.member = m.code) AS books_taken
FROM members m;
```

| name | books_taken |
|---|---|
| Amara | 4 |
| Jonas | 2 |
| Yuki | 0 |

- The small query needs its own brackets.
- `m.code` comes from the big query. It is the member whose turn it is.
- The small query gives one number. You can use it like any other number, so you can also calculate with it.
- `AS books_taken` gives the column a name.

## The question mark

In `stock.py`, the `?` stands for the item code that Python puts in. The query must keep exactly one `?`. Inside a small query you can use `i.code`.
