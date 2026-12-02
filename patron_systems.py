"""Data services for LCS System 7 (Pay a Fine) and System 8 (Hold Book)."""
import csv
import os
import sqlite3
import tempfile
from pathlib import Path


class PatronActionError(ValueError):
    pass


class PatronActionService:
    def __init__(self, db_path="users.db", books_path="books.csv"):
        self.db_path, self.books_path = Path(db_path), Path(books_path)
        if not self.db_path.exists() or not self.books_path.exists():
            raise FileNotFoundError("users.db and books.csv must exist in the project folder.")
        with self._connect() as con:
            con.execute("""CREATE TABLE IF NOT EXISTS fines (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER NOT NULL,
                amount REAL NOT NULL CHECK(amount > 0),
                reason TEXT NOT NULL DEFAULT 'Library fine',
                status TEXT NOT NULL DEFAULT 'Unpaid',
                created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
                paid_at TEXT,
                FOREIGN KEY(user_id) REFERENCES users(id))""")
            con.execute("""CREATE TABLE IF NOT EXISTS book_holds (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER NOT NULL,
                book_title TEXT NOT NULL,
                status TEXT NOT NULL DEFAULT 'Active',
                created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY(user_id) REFERENCES users(id),
                UNIQUE(user_id, book_title))""")

    def _connect(self):
        con = sqlite3.connect(self.db_path)
        con.row_factory = sqlite3.Row
        return con

    def _user_id(self, username):
        with self._connect() as con:
            row = con.execute("SELECT id FROM users WHERE username = ?", (str(username).strip(),)).fetchone()
        if not row:
            raise PatronActionError("Your patron account could not be found. Please log in again.")
        return row["id"]

    def get_unpaid_fines(self, username):
        uid = self._user_id(username)
        with self._connect() as con:
            rows = con.execute("""SELECT id, amount, reason, created_at FROM fines
                WHERE user_id = ? AND lower(status) = 'unpaid' ORDER BY created_at, id""", (uid,)).fetchall()
        return [dict(r) for r in rows]

    def pay_fine(self, username, fine_id):
        uid = self._user_id(username)
        try:
            fine_id = int(fine_id)
        except (TypeError, ValueError):
            raise PatronActionError("Select a valid fine to pay.")
        with self._connect() as con:
            cur = con.execute("""UPDATE fines SET status='Paid', paid_at=CURRENT_TIMESTAMP
                WHERE id=? AND user_id=? AND lower(status)='unpaid'""", (fine_id, uid))
            if cur.rowcount != 1:
                raise PatronActionError("That unpaid fine was not found.")
        return True

    def _read_books(self):
        with self.books_path.open(newline="", encoding="utf-8-sig") as f:
            reader = csv.DictReader(f)
            headers, rows = reader.fieldnames or [], list(reader)
        cols = {h.strip().casefold(): h for h in headers}
        if not cols.get("title") or not cols.get("status"):
            raise PatronActionError("The catalog must contain Title and Status columns.")
        return headers, rows, cols["title"], cols["status"]

    def available_books(self, query=""):
        _, rows, title_col, status_col = self._read_books()
        q = (query or "").strip().casefold()
        if not q:
            raise PatronActionError("Enter a book title to search.")
        return [{"title": r[title_col], "status": r[status_col]} for r in rows
                if q in (r.get(title_col) or "").casefold()
                and (r.get(status_col) or "").strip().casefold() == "available"]

    def place_hold(self, username, title):
        uid, title = self._user_id(username), (title or "").strip()
        if not title:
            raise PatronActionError("Enter the title of the book you want to hold.")
        headers, rows, title_col, status_col = self._read_books()
        matches = [r for r in rows if (r.get(title_col) or "").strip().casefold() == title.casefold()]
        if not matches:
            raise PatronActionError("Book not found. Check the title and try again.")
        if len(matches) > 1:
            raise PatronActionError("Multiple catalog entries have that title. Ask a librarian for help.")
        row = matches[0]
        if (row.get(status_col) or "").strip().casefold() != "available":
            raise PatronActionError("This book is not currently available to place on hold.")
        with self._connect() as con:
            exists = con.execute("""SELECT 1 FROM book_holds WHERE user_id=?
                AND lower(book_title)=lower(?) AND lower(status)='active'""", (uid, title)).fetchone()
            if exists:
                raise PatronActionError("You already have an active hold for this book.")
        row[status_col] = "On Hold"
        fd, tmp = tempfile.mkstemp(prefix=".books_", suffix=".csv", dir=str(self.books_path.parent))
        try:
            with os.fdopen(fd, "w", newline="", encoding="utf-8") as f:
                w = csv.DictWriter(f, fieldnames=headers, extrasaction="ignore")
                w.writeheader()
                w.writerows(rows)
            os.replace(tmp, self.books_path)
        finally:
            if os.path.exists(tmp):
                os.unlink(tmp)
        try:
            with self._connect() as con:
                con.execute("INSERT INTO book_holds (user_id, book_title) VALUES (?, ?)", (uid, title))
        except sqlite3.IntegrityError:
            raise PatronActionError("A hold for this book already exists.")
        return title

    def get_active_holds(self, username):
        uid = self._user_id(username)
        with self._connect() as con:
            rows = con.execute("""SELECT id, book_title, created_at FROM book_holds
                WHERE user_id=? AND lower(status)='active' ORDER BY created_at, id""", (uid,)).fetchall()
        return [dict(r) for r in rows]
