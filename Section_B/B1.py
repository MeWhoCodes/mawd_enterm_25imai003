import sqlite3

## ----------------------------- Table creaton --------------------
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
    ##---------------------------------------------------------


def print_city_stats():
    conn = connect()
    rows = conn.execute("""
        SELECT city, COUNT(*) AS student_count,
               ROUND(AVG(marks), 1) AS average_marks
        FROM students
        GROUP BY city
        ORDER BY average_marks DESC
    """).fetchall()
    conn.close()

    for row in rows:
        average = row["average_marks"]
        average_text = f"{average:.1f}" if average is not None else "N/A"
        print(
            f"{row['city']}: {row['student_count']} students, "
            f"average marks {average_text}"
        )


create_table()
print_city_stats()
##----------------------------------------------------------------------
## output:
"""
Pali: 2 students, average marks 90.0
Udaipur: 1 students, average marks 67.0
Jaipur: 2 students, average marks 54.0
Jodhpur: 1 students, average marks 45.0
"""