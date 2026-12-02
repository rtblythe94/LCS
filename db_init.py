<<<<<<< HEAD
import sqlite3

conn = sqlite3.connect("users.db")
conn.execute("""
    CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT UNIQUE NOT NULL,
        first_name TEXT NOT NULL,
        last_name TEXT NOT NULL,
        patron_phone TEXT,
        password TEXT NOT NULL,
        user_type TEXT NOT NULL,
        email TEXT UNIQUE NOT NULL,
        address TEXT NOT NULL
        )
    """)
conn.execute(
    "INSERT OR IGNORE INTO users (username, first_name, last_name, patron_phone, password, user_type, email, address) VALUES (?, ?,?,?,?,?,?, ?)",
    ("Mjin", "Mingxian", "Jin", "(336) 111-2222", "Password", "Librarian", "mjin@uncfsu.edu","1200 Murchison Rd, Fayetteville, NC")
     )
conn.execute(
    "INSERT OR IGNORE INTO users (username, first_name, last_name, patron_phone, password, user_type, email, address) VALUES (?, ?,?,?,?,?,?, ?)",
    ("Rblythe", "Robert", "Blythe", "(336) 111-2222","Password", "Patron","rblythe@broncos.uncfsu.edu","1200 Murchison Rd, Fayetteville, NC")
     )
conn.execute(
    "INSERT OR IGNORE INTO users (username, first_name, last_name, patron_phone, password, user_type, email, address)  VALUES (?, ?,?,?,?,?,?, ?)",
    ("Rbasurto", "Ricardo", "Basurto", "(910) 333-4444", "Password", "Patron&Librarian","rbasurto@broncos.uncfsu.edu","1200 Murchison Rd, Fayetteville, NC")
     )
conn.execute(
    "INSERT OR IGNORE INTO users (username, first_name, last_name, patron_phone, password, user_type, email, address) VALUES (?, ?,?,?,?,?,?, ?)",
    ("Aamjad", "Afifah", "amjad", "(910) 333-4444", "Password", "Librarian","aamjad@broncos.uncfsu.edu","1200 Murchison Rd, Fayetteville, NC")
     )
conn.execute(
    "INSERT OR IGNORE INTO users (username, first_name, last_name, patron_phone, password, user_type, email, address) VALUES (?, ?,?,?,?,?,?, ?)",
    ("Nbowser", "Nyrell", "Bowser", "(434) 555-6666", "Password", "Patron","nbowser@broncos.uncfsu.edu","1200 Murchison Rd, Fayetteville, NC")
     )
conn.execute(
    "INSERT OR IGNORE INTO users (username, first_name, last_name, patron_phone, password, user_type, email, address) VALUES (?, ?,?,?,?,?,?, ?)",
    ("Ztaylor", "Zaquan", "Taylor", "(434) 555-6666", "Password", "Patron&Librarian","ztaylor3@broncos.uncfsu.edu","1200 Murchison Rd, Fayetteville, NC")
     )
conn.execute(
    "INSERT OR IGNORE INTO users (username, first_name, last_name, patron_phone, password, user_type, email, address) VALUES (?, ?,?,?,?,?,?, ?)",
    ("Deaton", "Dell", "Eaton", "(123) 456-7890", "Password", "Patron", "dltme86@broncos.uncfsu.edu","1200 Murchison Rd, Fayetteville, NC")
    )
conn.commit()
conn.close()
=======
import sqlite3

conn = sqlite3.connect("users.db")
conn.execute("""
    CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT UNIQUE NOT NULL,
        first_name TEXT NOT NULL,
        last_name TEXT NOT NULL,
        patron_phone TEXT,
        password TEXT NOT NULL,
        user_type TEXT NOT NULL,
        email TEXT UNIQUE NOT NULL,
        address TEXT NOT NULL
        )
    """)
conn.execute(
    "INSERT OR IGNORE INTO users (username, first_name, last_name, patron_phone, password, user_type, email, address) VALUES (?, ?,?,?,?,?,?, ?)",
    ("Mjin", "Mingxian", "Jin", "(336) 111-2222", "Password", "Librarian", "mjin@uncfsu.edu","1200 Murchison Rd, Fayetteville, NC")
     )
conn.execute(
    "INSERT OR IGNORE INTO users (username, first_name, last_name, patron_phone, password, user_type, email, address) VALUES (?, ?,?,?,?,?,?, ?)",
    ("Rblythe", "Robert", "Blythe", "(336) 111-2222","Password", "Patron","rblythe@broncos.uncfsu.edu","1200 Murchison Rd, Fayetteville, NC")
     )
conn.execute(
    "INSERT OR IGNORE INTO users (username, first_name, last_name, patron_phone, password, user_type, email, address)  VALUES (?, ?,?,?,?,?,?, ?)",
    ("Rbasurto", "Ricardo", "Basurto", "(910) 333-4444", "Password", "Patron&Librarian","rbasurto@broncos.uncfsu.edu","1200 Murchison Rd, Fayetteville, NC")
     )
conn.execute(
    "INSERT OR IGNORE INTO users (username, first_name, last_name, patron_phone, password, user_type, email, address) VALUES (?, ?,?,?,?,?,?, ?)",
    ("Aamjad", "Afifah", "amjad", "(910) 333-4444", "Password", "Librarian","aamjad@broncos.uncfsu.edu","1200 Murchison Rd, Fayetteville, NC")
     )
conn.execute(
    "INSERT OR IGNORE INTO users (username, first_name, last_name, patron_phone, password, user_type, email, address) VALUES (?, ?,?,?,?,?,?, ?)",
    ("Nbowser", "Nyrell", "Bowser", "(434) 555-6666", "Password", "Patron","nbowser@broncos.uncfsu.edu","1200 Murchison Rd, Fayetteville, NC")
     )
conn.execute(
    "INSERT OR IGNORE INTO users (username, first_name, last_name, patron_phone, password, user_type, email, address) VALUES (?, ?,?,?,?,?,?, ?)",
    ("Ztaylor", "Zaquan", "Taylor", "(434) 555-6666", "Password", "Patron&Librarian","ztaylor3@broncos.uncfsu.edu","1200 Murchison Rd, Fayetteville, NC")
     )
conn.execute(
    "INSERT OR IGNORE INTO users (username, first_name, last_name, patron_phone, password, user_type, email, address) VALUES (?, ?,?,?,?,?,?, ?)",
    ("Deaton", "Dell", "Eaton", "(123) 456-7890", "Password", "Patron", "dltme86@broncos.uncfsu.edu","1200 Murchison Rd, Fayetteville, NC")
    )
conn.commit()
conn.close()
>>>>>>> a0be446e557b5a52cd287904ce9b5c64deceaaf2
