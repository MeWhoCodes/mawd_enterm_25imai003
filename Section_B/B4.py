import sqlite3
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

## ------------------ Table creation-----------------------------
DB = "college.db"

def connect():
    conn = sqlite3.connect(DB)
    conn.row_factory = sqlite3.Row  
    return conn

def create_table():
    conn = connect()
    conn.execute("""
            CREATE TABLE IF NOT EXISTS students (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                course TEXT,
                city TEXT,
                marks INTEGER
            )
    """)


    college_entries = [
        (1, "Aman", "BSc", "Jaipur", 78),
        (2, "Priya", "BCA", "Pali", 88),
        (3, "Rahul", "BSc", "Jodhpur", 45),
        (4, "Sneha", "BSc", "Pali", 92),
        (5, "Karan", "BCA", "Jaipur", 30),
        (6, "Meera", "BCA", "Udaipur", 67),
    ]

    student_count = conn.execute(
        "SELECT COUNT(*) FROM students"
    ).fetchone()[0]
    if student_count == 0:
        conn.executemany("""
            INSERT INTO students (id, name, course, city, marks)
            VALUES (?, ?, ?, ?, ?)
        """, college_entries)

    conn.commit()
    conn.close()

    ##---------------------------------------------------------------------


class StudentUpdate(BaseModel):
    name: str
    course: str
    city: str
    marks: int = Field(ge=0, le=100)


app = FastAPI()
create_table()


@app.put("/students/{student_id}")
def update_student(student_id: int, student: StudentUpdate):
    conn = connect()
    try:
        cursor = conn.execute(
            """
            UPDATE students
            SET name = ?, course = ?, city = ?, marks = ?
            WHERE id = ?
            """,
            (student.name, student.course, student.city, student.marks, student_id),
        )
        if cursor.rowcount == 0:
            raise HTTPException(status_code=404, detail="Student not found")

        conn.commit()
        row = conn.execute(
            "SELECT id, name, course, city, marks FROM students WHERE id = ?",
            (student_id,),
        ).fetchone()
        return dict(row)
    finally:
        conn.close()
##------------------------------------------------------------------
## Output: also see the attached B4i.png and B4ii.png
"""
A request with "marks": 150 gets 422 Unprocessable code because Pydantic
rejects the value before request reaches the endpoint runs.
A valid update returned 200, and a missing student will return 404.
"""


