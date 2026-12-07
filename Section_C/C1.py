from datetime import date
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
    try:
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
    finally:
        conn.close()


def add_book(title, author, copies):
    conn = connect()
    try:
        with conn:
            cursor = conn.execute(
                "INSERT INTO books (title, author, copies) VALUES (?, ?, ?)",
                (title, author, copies),
            )
            return cursor.lastrowid
    finally:
        conn.close()


def issue_book(book_id, student_name):
    conn = connect()
    try:
        with conn:
            conn.execute("BEGIN IMMEDIATE")
            book = conn.execute(
                "SELECT title, copies FROM books WHERE id = ?",
                (book_id,),
            ).fetchone()
            if book is None:
                print(f"Book not found: {book_id}")
                return None
            if book["copies"] is None or book["copies"] <= 0:
                print(f"Not available: {book['title']}")
                return None

            updated = conn.execute(
                "UPDATE books SET copies = copies - 1 "
                "WHERE id = ? AND copies > 0",
                (book_id,),
            )
            if updated.rowcount == 0:
                print(f"Not available: {book['title']}")
                return None

            cursor = conn.execute(
                """
                INSERT INTO issues (book_id, student_name, issue_date)
                VALUES (?, ?, ?)
                """,
                (book_id, student_name, date.today().isoformat()),
            )
            issue_id = cursor.lastrowid

        print(f"Issue ID: {issue_id}")
        return issue_id
    finally:
        conn.close()


def return_book(issue_id):
    conn = connect()
    try:
        with conn:
            conn.execute("BEGIN IMMEDIATE")
            issue = conn.execute(
                "SELECT book_id, returned FROM issues WHERE id = ?",
                (issue_id,),
            ).fetchone()
            if issue is None:
                print(f"Error: issue not found: {issue_id}")
                return False
            if issue["returned"]:
                print(f"Error: issue already returned: {issue_id}")
                return False

            updated = conn.execute(
                "UPDATE issues SET returned = 1 "
                "WHERE id = ? AND returned = 0",
                (issue_id,),
            )
            if updated.rowcount == 0:
                print(f"Error: issue already returned: {issue_id}")
                return False

            conn.execute(
                "UPDATE books SET copies = copies + 1 WHERE id = ?",
                (issue["book_id"],),
            )

        print(f"Returned issue: {issue_id}")
        return True
    finally:
        conn.close()


def report():
    conn = connect()
    try:
        books = conn.execute(
            "SELECT title, copies FROM books ORDER BY id"
        ).fetchall()
        issues = conn.execute("""
            SELECT issues.student_name, books.title
            FROM issues
            JOIN books ON books.id = issues.book_id
            WHERE issues.returned = 0
            ORDER BY issues.id
        """).fetchall()
    finally:
        conn.close()

    for book in books:
        print(f"{book['title']}: {book['copies']} copies available")
    for issue in issues:
        print(f"{issue['student_name']}-{issue['title']}")





