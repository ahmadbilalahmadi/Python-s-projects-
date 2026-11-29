import sqlite3

def run_sqlite_basics():
    conn = sqlite3.connect("university.db")
    cursor = conn.cursor()

    cursor.execute("DROP TABLE IF EXISTS students")
    cursor.execute("""
        CREATE TABLE students (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            student_id TEXT NOT NULL UNIQUE,
            name TEXT NOT NULL,
            department TEXT NOT NULL,
            semester INTEGER NOT NULL
        )
    """)

    sample_students = [
        ("CS-101", "Ahmad Zia", "Computer Science", 4),
        ("SE-102", "Mariam Rahimi", "Software Engineering", 6),
        ("IT-103", "Bilal Karimi", "Information Technology", 4),
        ("CS-104", "Zahra Ahmadi", "Computer Science", 2),
        ("SE-105", "Omid Wardak", "Software Engineering", 6),
    ]

    cursor.executemany(
        "INSERT INTO students (student_id, name, department, semester) VALUES (?, ?, ?, ?)",
        sample_students
    )
    conn.commit()

    print("--- All Initial Student Records ---")
    cursor.execute("SELECT id, student_id, name, department, semester FROM students")
    for row in cursor.fetchall():
        print(row)

    target_semester = 4
    print(f"\n--- Students in Semester {target_semester} ---")
    cursor.execute(
        "SELECT id, student_id, name, department, semester FROM students WHERE semester = ?",
        (target_semester,)
    )
    for row in cursor.fetchall():
        print(row)

    cursor.execute(
        "UPDATE students SET department = ? WHERE student_id = ?",
        ("Artificial Intelligence", "CS-101")
    )
    conn.commit()
    print("\nUpdated department for CS-101 to Artificial Intelligence.")

    delete_id = 3
    cursor.execute("DELETE FROM students WHERE id = ?", (delete_id,))
    conn.commit()
    print(f"Deleted student record with ID = {delete_id}.")

    print("\n--- Final Table Contents ---")
    cursor.execute("SELECT id, student_id, name, department, semester FROM students")
    for row in cursor.fetchall():
        print(row)

    conn.close()

if __name__ == "__main__":
    run_sqlite_basics()
