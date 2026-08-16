import streamlit as st
import sqlite3

from database import get_student_ai_data
from intervention import generate_teacher_alert
# 🔐 Login protection

if not st.session_state.get("logged_in", False):
    st.warning("🔐 Please login first.")
    st.switch_page("pages/login.py")

if st.session_state.get("role") != "Teacher":
    st.error("🚫 Access denied. Teacher login required.")
    st.stop()

if st.sidebar.button("🚪 Logout"):
    st.session_state.clear()
    st.switch_page("pages/login.py")

if st.sidebar.button("🚪 Logout"):
    st.session_state.clear()
    st.switch_page("pages/login.py")
    
st.title("👩‍🏫 Teacher Dashboard")
st.write("Manage academic activities and student performance.")

conn = sqlite3.connect("data/education.db")

students = conn.execute(
    "SELECT id, name FROM students"
).fetchall()

courses = conn.execute(
    "SELECT id, name FROM courses"
).fetchall()

if not students or not courses:
    st.warning("Students or courses are not available.")
    conn.close()
    st.stop()

student_names = [s[1] for s in students]
course_names = [c[1] for c in courses]

selected_student = st.selectbox(
    "👨‍🎓 Select Student",
    student_names
)

selected_course = st.selectbox(
    "📚 Select Course",
    course_names
)

student_id = next(
    s[0] for s in students
    if s[1] == selected_student
)

course_id = next(
    c[0] for c in courses
    if c[1] == selected_course
)

st.divider()

# ---------------- ATTENDANCE ----------------

st.subheader("📅 Record Attendance")

attendance = st.number_input(
    "Attendance Percentage",
    min_value=0.0,
    max_value=100.0,
    value=75.0,
    step=1.0
)

if st.button("Save Attendance"):

    conn.execute("""
        INSERT INTO attendance
        (student_id, course_id, percentage)
        VALUES (?, ?, ?)
    """, (student_id, course_id, attendance))

    conn.commit()

    st.success("✅ Attendance saved successfully!")

st.divider()

# ---------------- ASSIGNMENT ----------------

st.subheader("📝 Create Assignment")

assignment_title = st.text_input(
    "Assignment Title"
)

due_date = st.date_input(
    "Due Date"
)

if st.button("Create Assignment"):

    if assignment_title.strip():

        conn.execute("""
            INSERT INTO assignments
            (course_id, title, due_date)
            VALUES (?, ?, ?)
        """, (
            course_id,
            assignment_title,
            str(due_date)
        ))

        conn.commit()

        st.success(
            "✅ Assignment created successfully!"
        )

    else:
        st.warning(
            "Please enter an assignment title."
        )

st.divider()

# ---------------- EXAM ----------------

st.subheader("🧾 Create Examination")

exam_name = st.text_input(
    "Examination Name"
)

if st.button("Create Examination"):

    if exam_name.strip():

        conn.execute("""
            INSERT INTO exams
            (course_id, exam_name)
            VALUES (?, ?)
        """, (
            course_id,
            exam_name
        ))

        conn.commit()

        st.success(
            "✅ Examination created successfully!"
        )

    else:
        st.warning(
            "Please enter an examination name."
        )

st.divider()

# ---------------- EXAM MARKS ----------------

st.subheader("📊 Enter Examination Marks")

exams = conn.execute("""
    SELECT id, exam_name
    FROM exams
    WHERE course_id = ?
    ORDER BY id DESC
""", (course_id,)).fetchall()

if exams:

    exam_names = [exam[1] for exam in exams]

    selected_exam = st.selectbox(
        "Select Examination",
        exam_names
    )

    exam_id = next(
        exam[0]
        for exam in exams
        if exam[1] == selected_exam
    )

    exam_marks = st.number_input(
        "Marks",
        min_value=0.0,
        max_value=100.0,
        value=0.0,
        step=1.0
    )

    if st.button("Save Exam Marks"):

        conn.execute("""
            INSERT INTO exam_marks
            (student_id, exam_id, marks)
            VALUES (?, ?, ?)
        """, (
            student_id,
            exam_id,
            exam_marks
        ))

        conn.commit()

        st.success(
            "✅ Examination marks saved!"
        )

else:
    st.info(
        "Create an examination first."
    )

st.divider()

# ---------------- CURRENT STUDENT DATA ----------------

st.subheader("📈 Current Student Data")

latest_attendance = conn.execute("""
    SELECT percentage
    FROM attendance
    WHERE student_id = ?
    AND course_id = ?
    ORDER BY id DESC
    LIMIT 1
""", (
    student_id,
    course_id
)).fetchone()

if latest_attendance:
    st.metric(
        "Latest Attendance",
        f"{latest_attendance[0]}%"
    )

latest_mark = conn.execute("""
    SELECT exam_marks.marks
    FROM exam_marks
    JOIN exams
    ON exam_marks.exam_id = exams.id
    WHERE exam_marks.student_id = ?
    AND exams.course_id = ?
    ORDER BY exam_marks.id DESC
    LIMIT 1
""", (
    student_id,
    course_id
)).fetchone()

if latest_mark:
    st.metric(
        "Latest Exam Mark",
        f"{latest_mark[0]}%"
    )
st.divider()

# ---------------- AI TEACHER ALERT ----------------

st.subheader("🚨 AI Academic Intervention")

ai_data = get_student_ai_data(student_id)
ai_data["name"] = selected_student

alert = generate_teacher_alert(ai_data)

# Risk level
if alert["risk"] == "HIGH":
    st.error(f"🔴 HIGH RISK — {alert['health_score']}/100")

elif alert["risk"] == "MEDIUM":
    st.warning(f"🟠 MEDIUM RISK — {alert['health_score']}/100")

else:
    st.success(f"🟢 LOW RISK — {alert['health_score']}/100")

# Reasons
st.markdown("### 🔍 Why is this student at risk?")

if alert["reasons"]:

    for reason in alert["reasons"]:
        st.write(f"⚠️ {reason}")

else:
    st.success("✅ No major academic issues detected.")

# Recommended action
st.markdown("### 👩‍🏫 Recommended Teacher Action")

st.info(
    f"💡 {alert['recommended_action']}"
)
conn.close()
