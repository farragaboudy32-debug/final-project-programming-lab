import sqlite3


class database:
    """Talks to the SQLite file. Only this class writes SQL."""

    def __init__(self, path="hospital.db"):
        self.conn = sqlite3.connect(path, check_same_thread=False)
        self.conn.row_factory = sqlite3.Row      # lets us use row["name"]
        self.create_tables()

    def create_tables(self):
        self.conn.executescript("""
            CREATE TABLE IF NOT EXISTS people (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                role TEXT, name TEXT, email TEXT UNIQUE, password TEXT,
                birthday TEXT, department TEXT, speciality TEXT, ward TEXT
            );
            CREATE TABLE IF NOT EXISTS appointments (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                patient_id INTEGER, doctor_id INTEGER,
                date TEXT, time TEXT, reason TEXT
            );
            CREATE TABLE IF NOT EXISTS notes (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                patient_id INTEGER, author_id INTEGER, date TEXT, text TEXT
            );
            CREATE TABLE IF NOT EXISTS bills (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                patient_id INTEGER, date TEXT, description TEXT,
                amount REAL, paid INTEGER DEFAULT 0
            );
        """)
        self.conn.commit()

    def run(self, sql, values=()):
        """INSERT / UPDATE. Returns the new row's id."""
        cursor = self.conn.execute(sql, values)
        self.conn.commit()
        return cursor.lastrowid

    def fetch_one(self, sql, values=()):
        return self.conn.execute(sql, values).fetchone()

    def fetch_all(self, sql, values=()):
        return self.conn.execute(sql, values).fetchall()
