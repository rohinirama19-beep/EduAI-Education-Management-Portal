import sqlite3
import os

os.makedirs("data", exist_ok=True)

DB = "data/education.db"


def get_connection():
    return sqlite3.connect(DB)


def create_tables():
    conn = get_connection()
    cursor = conn.cursor()

    # ---------------- STUDENTS ----------------
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS students (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        email TEXT,
        department TEXT,
        year INTEGER
    )
    """)

    # ---------------- TEACHERS ----------------
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS teachers (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        email TEXT,
        department TEXT
    )
    """)

    # ---------------- COURSES ----------------
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS courses (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        code TEXT,
        teacher_id INTEGER
    )
    """)

    # ---------------- ATTENDANCE ----------------
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS attendance (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        student_id INTEGER,
        course_id INTEGER,
        percentage REAL
    )
    """)

    # ---------------- ASSIGNMENTS ----------------
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS assignments (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        course_id INTEGER,
        title TEXT,
        due_date TEXT
    )
    """)

    # ---------------- SUBMISSIONS ----------------
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS submissions (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        student_id INTEGER,
        assignment_id INTEGER,
        submission_text TEXT,
        status TEXT DEFAULT 'Submitted'
    )
    """)

    # ---------------- EXAMS ----------------
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS exams (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        course_id INTEGER,
        exam_name TEXT
    )
    """)

    # ---------------- GENERAL COURSE MARKS ----------------
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS marks (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        student_id INTEGER,
        course_id INTEGER,
        marks REAL
    )
    """)

    # ---------------- EXAM-SPECIFIC MARKS ----------------
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS exam_marks (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        student_id INTEGER,
        exam_id INTEGER,
        marks REAL
    )
    """)

    # ---------------- SAMPLE DATA ----------------
    cursor.execute("SELECT COUNT(*) FROM students")

    if cursor.fetchone()[0] == 0:

        # Student
        cursor.execute("""
        INSERT INTO students
        (name, email, department, year)
        VALUES (?, ?, ?, ?)
        """, (
            "Rohini",
            "rohini@example.com",
            "CSBS",
            1
        ))

        # Courses
        cursor.execute("""
        INSERT INTO courses
        (name, code)
        VALUES (?, ?)
        """, (
            "Data Structures",
            "CS201"
        ))

        cursor.execute("""
        INSERT INTO courses
        (name, code)
        VALUES (?, ?)
        """, (
            "Operating Systems",
            "CS202"
        ))

        cursor.execute("""
        INSERT INTO courses
        (name, code)
        VALUES (?, ?)
        """, (
            "Python Programming",
            "CS203"
        ))

        # Attendance
        cursor.execute("""
        INSERT INTO attendance
        (student_id, course_id, percentage)
        VALUES (?, ?, ?)
        """, (1, 1, 78))

        cursor.execute("""
        INSERT INTO attendance
        (student_id, course_id, percentage)
        VALUES (?, ?, ?)
        """, (1, 2, 85))

        cursor.execute("""
        INSERT INTO attendance
        (student_id, course_id, percentage)
        VALUES (?, ?, ?)
        """, (1, 3, 92))

        # Course Marks
        cursor.execute("""
        INSERT INTO marks
        (student_id, course_id, marks)
        VALUES (?, ?, ?)
        """, (1, 1, 72))

        cursor.execute("""
        INSERT INTO marks
        (student_id, course_id, marks)
        VALUES (?, ?, ?)
        """, (1, 2, 81))

        cursor.execute("""
        INSERT INTO marks
        (student_id, course_id, marks)
        VALUES (?, ?, ?)
        """, (1, 3, 88))

    conn.commit()
    conn.close()


# =========================================================
# EXISTING ACADEMIC DATA INTERFACE
# =========================================================

def get_student_academic_data(student_id):

    conn = get_connection()
    cursor = conn.cursor()

    data = cursor.execute("""
        SELECT
            courses.id,
            courses.name,

            COALESCE(
                (
                    SELECT percentage
                    FROM attendance
                    WHERE student_id = ?
                    AND course_id = courses.id
                    ORDER BY id DESC
                    LIMIT 1
                ), 0
            ) AS attendance,

            COALESCE(
                (
                    SELECT AVG(marks)
                    FROM marks
                    WHERE student_id = ?
                    AND course_id = courses.id
                ), 0
            ) AS course_marks,

            (
                SELECT COUNT(*)
                FROM assignments
                WHERE course_id = courses.id
            ) AS total_assignments

        FROM courses
    """, (
        student_id,
        student_id
    )).fetchall()

    conn.close()

    return data


# =========================================================
# AI DATA INTERFACE
# =========================================================

def get_student_ai_data(student_id):

    conn = get_connection()
    cursor = conn.cursor()

    # ---------------- ATTENDANCE ----------------

    attendance = cursor.execute("""
        SELECT AVG(percentage)
        FROM attendance
        WHERE student_id = ?
    """, (
        student_id,
    )).fetchone()[0]

    attendance = attendance or 0

    # ---------------- ASSIGNMENT SCORE ----------------
    # Assignment score is based on submission completion.

    total_assignments = cursor.execute("""
        SELECT COUNT(*)
        FROM assignments
    """).fetchone()[0]

    submitted_assignments = cursor.execute("""
        SELECT COUNT(*)
        FROM submissions
        WHERE student_id = ?
    """, (
        student_id,
    )).fetchone()[0]

    if total_assignments > 0:

        assignment_score = (
            submitted_assignments /
            total_assignments
        ) * 100

    else:

        assignment_score = 0

    # ---------------- EXAM SCORE ----------------

    exam_score = cursor.execute("""
        SELECT AVG(marks)
        FROM exam_marks
        WHERE student_id = ?
    """, (
        student_id,
    )).fetchone()[0]

    exam_score = exam_score or 0

    # ---------------- SUBJECT-WISE MARKS ----------------

    subject_rows = cursor.execute("""
        SELECT
            courses.name,
            AVG(marks.marks)
        FROM marks
        JOIN courses
        ON marks.course_id = courses.id
        WHERE marks.student_id = ?
        GROUP BY courses.id
    """, (
        student_id,
    )).fetchall()

    subjects = {}

    for subject, score in subject_rows:

        subjects[subject] = round(
            score,
            2
        )

    # ---------------- PENDING ASSIGNMENTS ----------------

    pending_assignments = cursor.execute("""
        SELECT COUNT(*)
        FROM assignments
        WHERE id NOT IN (
            SELECT assignment_id
            FROM submissions
            WHERE student_id = ?
        )
    """, (
        student_id,
    )).fetchone()[0]

    conn.close()

    # ---------------- RETURN AI DATA ----------------

    return {
        "attendance": round(
            attendance,
            2
        ),

        "assignment_score": round(
            assignment_score,
            2
        ),

        "exam_score": round(
            exam_score,
            2
        ),

        "subjects": subjects,

        "pending_assignments":
            pending_assignments
    }


# =========================================================
# TEST DATABASE → AI DATA
# =========================================================

if __name__ == "__main__":

    create_tables()

    data = get_student_ai_data(1)

    print("\n===== DATABASE AI DATA =====")

    print("\nAttendance:")
    print(data["attendance"])

    print("\nAssignment Score:")
    print(data["assignment_score"])

    print("\nExam Score:")
    print(data["exam_score"])

    print("\nSubjects:")
    for subject, score in data["subjects"].items():
        print(f"- {subject}: {score}%")

    print("\nPending Assignments:")
    print(data["pending_assignments"])

    print("\nComplete Data:")
    print(data)