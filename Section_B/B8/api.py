import sqlite3
from pathlib import Path

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware


DB = Path(__file__).resolve().parent.parent / "college.db"


def connect():
    conn = sqlite3.connect(DB)
    conn.row_factory = sqlite3.Row
    return conn


def create_table():
    conn = connect()
    try:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS students (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                course TEXT,
                city TEXT,
                marks INTEGER
            )
        """)

        student_count = conn.execute(
            "SELECT COUNT(*) FROM students"
        ).fetchone()[0]
        if student_count == 0:
            conn.executemany(
                """
                INSERT INTO students (id, name, course, city, marks)
                VALUES (?, ?, ?, ?, ?)
                """,
                [
                    (1, "Aman", "BSc", "Jaipur", 78),
                    (2, "Priya", "BCA", "Pali", 88),
                    (3, "Rahul", "BSc", "Jodhpur", 45),
                    (4, "Sneha", "BSc", "Pali", 92),
                    (5, "Karan", "BCA", "Jaipur", 30),
                    (6, "Meera", "BCA", "Udaipur", 67),
                ],
            )

        conn.commit()
    finally:
        conn.close()


app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["GET"],
    allow_headers=["*"],
)

create_table()


@app.get("/students")
def get_students():
    conn = connect()
    try:
        rows = conn.execute(
            "SELECT id, name, course, city, marks FROM students"
        ).fetchall()
        return [dict(row) for row in rows]
    finally:
        conn.close()
