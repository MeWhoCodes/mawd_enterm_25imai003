import sqlite3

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


def search_students(conn, text):
    return conn.execute(
        "SELECT name, city FROM students WHERE instr(lower(name), lower(?)) > 0",
        (text,),
    ).fetchall()

conn = connect()
rows = search_students(conn,"ra")
for row in rows:
    print("Name:",row["name"], "| City:", row["city"])

##----------------------------------------------------------------
## Output:
"""
Name: Rahul | City: Jodhpur
Name: Karan | City: Jaipur
Name: Meera | City: Udaipur
"""