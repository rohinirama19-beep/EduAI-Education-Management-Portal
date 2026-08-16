import streamlit as st
import sqlite3
import pandas as pd

from database import get_student_ai_data
from reports import generate_report

# 🔐 Login protection

if not st.session_state.get("logged_in", False):
    st.warning("🔐 Please login first.")
    st.switch_page("pages/login.py")

if st.session_state.get("role") != "Admin":
    st.error("🚫 Access denied. Admin login required.")
    st.stop()

st.title("👨‍💼 Admin Dashboard")
st.write("Manage the Education Management Portal.")

conn = sqlite3.connect("data/education.db")

# ---------------- STATISTICS ----------------

st.subheader("📊 Overall Statistics")

students_count = conn.execute(
    "SELECT COUNT(*) FROM students"
).fetchone()[0]

teachers_count = conn.execute(
    "SELECT COUNT(*) FROM teachers"
).fetchone()[0]

courses_count = conn.execute(
    "SELECT COUNT(*) FROM courses"
).fetchone()[0]

assignments_count = conn.execute(
    "SELECT COUNT(*) FROM assignments"
).fetchone()[0]

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric("👨‍🎓 Students", students_count)

with col2:
    st.metric("👩‍🏫 Teachers", teachers_count)

with col3:
    st.metric("📚 Courses", courses_count)

with col4:
    st.metric("📝 Assignments", assignments_count)

st.divider()

# ---------------- STUDENTS ----------------

st.subheader("👨‍🎓 Student Management")

students = conn.execute("""
    SELECT id, name, email, department, year
    FROM students
""").fetchall()

if students:
    df_students = pd.DataFrame(
        students,
        columns=[
            "ID",
            "Name",
            "Email",
            "Department",
            "Year"
        ]
    )

    st.dataframe(
        df_students,
        use_container_width=True,
        hide_index=True
    )

st.divider()

# ---------------- ADD STUDENT ----------------

st.subheader("➕ Add Student")

with st.form("add_student"):

    name = st.text_input("Student Name")
    email = st.text_input("Email")
    department = st.text_input("Department")
    year = st.number_input(
        "Year",
        min_value=1,
        max_value=5,
        value=1
    )

    submit_student = st.form_submit_button(
        "Add Student"
    )

    if submit_student:

        if name and email and department:

            conn.execute("""
                INSERT INTO students
                (name, email, department, year)
                VALUES (?, ?, ?, ?)
            """, (
                name,
                email,
                department,
                year
            ))

            conn.commit()

            st.success(
                "✅ Student added successfully!"
            )

        else:
            st.warning(
                "Please fill all student details."
            )

st.divider()

# ---------------- TEACHERS ----------------

st.subheader("👩‍🏫 Teacher Management")

teachers = conn.execute("""
    SELECT id, name, email, department
    FROM teachers
""").fetchall()

if teachers:

    df_teachers = pd.DataFrame(
        teachers,
        columns=[
            "ID",
            "Name",
            "Email",
            "Department"
        ]
    )

    st.dataframe(
        df_teachers,
        use_container_width=True,
        hide_index=True
    )

else:
    st.info("No teachers available yet.")

st.divider()

# ---------------- ADD TEACHER ----------------

st.subheader("➕ Add Teacher")

with st.form("add_teacher"):

    teacher_name = st.text_input(
        "Teacher Name"
    )

    teacher_email = st.text_input(
        "Teacher Email"
    )

    teacher_department = st.text_input(
        "Teacher Department"
    )

    submit_teacher = st.form_submit_button(
        "Add Teacher"
    )

    if submit_teacher:

        if (
            teacher_name
            and teacher_email
            and teacher_department
        ):

            conn.execute("""
                INSERT INTO teachers
                (name, email, department)
                VALUES (?, ?, ?)
            """, (
                teacher_name,
                teacher_email,
                teacher_department
            ))

            conn.commit()

            st.success(
                "✅ Teacher added successfully!"
            )

        else:
            st.warning(
                "Please fill all teacher details."
            )

st.divider()

# ---------------- COURSES ----------------

st.subheader("📚 Course Management")

courses = conn.execute("""
    SELECT id, name, code
    FROM courses
""").fetchall()

if courses:

    df_courses = pd.DataFrame(
        courses,
        columns=[
            "ID",
            "Course",
            "Code"
        ]
    )

    st.dataframe(
        df_courses,
        use_container_width=True,
        hide_index=True
    )

st.divider()

# ---------------- ADD COURSE ----------------

st.subheader("➕ Add Course")

with st.form("add_course"):

    course_name = st.text_input(
        "Course Name"
    )

    course_code = st.text_input(
        "Course Code"
    )

    submit_course = st.form_submit_button(
        "Add Course"
    )

    if submit_course:

        if course_name and course_code:

            conn.execute("""
                INSERT INTO courses
                (name, code)
                VALUES (?, ?)
            """, (
                course_name,
                course_code
            ))

            conn.commit()

            st.success(
                "✅ Course added successfully!"
            )

        else:
            st.warning(
                "Enter course name and code."
            )

st.divider()

# ---------------- ACADEMIC OVERVIEW ----------------

st.subheader("📈 Academic Overview")

avg_attendance = conn.execute("""
    SELECT AVG(percentage)
    FROM attendance
""").fetchone()[0]

avg_marks = conn.execute("""
    SELECT AVG(marks)
    FROM marks
""").fetchone()[0]

col1, col2 = st.columns(2)

with col1:
    st.metric(
        "Average Attendance",
        f"{avg_attendance:.1f}%"
        if avg_attendance
        else "0%"
    )

with col2:
    st.metric(
        "Average Course Marks",
        f"{avg_marks:.1f}%"
        if avg_marks
        else "0%"
    )

st.divider()

# ---------------- AI ACADEMIC REPORT ----------------

st.subheader("🤖 AI Academic Reports")

student_list = conn.execute("""
    SELECT id, name
    FROM students
""").fetchall()

if student_list:

    student_names = [student[1] for student in student_list]

    selected_student = st.selectbox(
        "Select Student for AI Report",
        student_names
    )

    selected_student_id = next(
        student[0]
        for student in student_list
        if student[1] == selected_student
    )

    # Get real student data
    ai_student = get_student_ai_data(
        selected_student_id
    )

    ai_student["name"] = selected_student

    # Generate report
    report = generate_report(ai_student)

    st.markdown("### 📊 Academic Intelligence")

    col1, col2 = st.columns(2)

    with col1:
        st.metric(
            "🧠 Academic Health",
            f"{report['health_score']}/100"
        )

    with col2:

        if report["risk_level"] == "HIGH":
            st.error(
                f"🔴 Risk: {report['risk_level']}"
            )

        elif report["risk_level"] == "MEDIUM":
            st.warning(
                f"🟠 Risk: {report['risk_level']}"
            )

        else:
            st.success(
                f"🟢 Risk: {report['risk_level']}"
            )

    st.markdown("### 📚 Weak Subjects")

    if report["weak_subjects"]:

        for subject in report["weak_subjects"]:

            st.warning(
                f"⚠️ {subject['subject']} — "
                f"{subject['score']}%"
            )

    else:
        st.success(
            "✅ No weak subjects detected."
        )

    st.markdown("### 💡 AI Recommendations")

    for recommendation in report["recommendations"]:

        st.info(
            f"💡 {recommendation}"
        )

else:
    st.info("No students available.")

conn.close()