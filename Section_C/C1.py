import sqlite3

## ------------------------ Table creation --------------------
DB = "library.db"

def connect():
    conn = sqlite3.connect(DB)
    conn.row_factory = sqlite3.Row  
    conn.execute("PRAGMA foreign_keys = ON")
    return conn

def create_table():
    conn = connect()
    conn.execute("""
            CREATE TABLE IF NOT EXISTS books (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                author TEXT,
                copies INTEGER
            )
    """)

    conn.execute("""
        CREATE TABLE IF NOT EXISTS issues (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            book_id INTEGER NOT NULL,
            student_name TEXT,
            issue_date TEXT,
            returned INTEGER NOT NULL DEFAULT 0 CHECK (returned IN (0, 1)),
            FOREIGN KEY (book_id) REFERENCES books(id)
        )
    """)
    


   
    conn.commit()
    conn.close()

