import streamlit as st
import sqlite3
import pandas as pd
import plotly.express as px

from database import get_student_ai_data
from ai_engine import analyze_student
from intervention import generate_recovery_plan
# 🔐 Login protection

# 🔐 Login protection

if not st.session_state.get("logged_in", False):
    st.warning("🔐 Please login first.")
    st.switch_page("pages/login.py")

if st.session_state.get("role") != "Student":
    st.error("🚫 Access denied. Student login required.")
    st.stop()

if st.sidebar.button("🚪 Logout"):
    st.session_state.clear()
    st.switch_page("pages/login.py")

# =====================================================
# DATABASE CONNECTION
# =====================================================

conn = sqlite3.connect("data/education.db")


# =====================================================
# STUDENT DETAILS
# =====================================================

st.title("👨‍🎓 Student Dashboard")

student = conn.execute("""
    SELECT id, name, email, department, year
    FROM students
    WHERE id = 1
""").fetchone()


if not student:
    st.error("Student record not found.")
    conn.close()
    st.stop()


student_id, name, email, department, year = student

st.subheader(f"Welcome, {name} 👋")


col1, col2, col3 = st.columns(3)

with col1:
    st.write("**Department**")
    st.write(department)

with col2:
    st.write("**Year**")
    st.write(year)

with col3:
    st.write("**Email**")
    st.write(email)


st.divider()


# =====================================================
# ACADEMIC SUMMARY
# =====================================================

attendance_result = conn.execute("""
    SELECT AVG(percentage)
    FROM attendance
    WHERE student_id = ?
""", (student_id,)).fetchone()[0]

average_marks_result = conn.execute("""
    SELECT AVG(marks)
    FROM marks
    WHERE student_id = ?
""", (student_id,)).fetchone()[0]

course_count = conn.execute("""
    SELECT COUNT(*)
    FROM courses
""").fetchone()[0]


attendance = attendance_result or 0
average_marks = average_marks_result or 0


col1, col2, col3 = st.columns(3)

with col1:
    st.metric(
        "📅 Attendance",
        f"{attendance:.1f}%"
    )

with col2:
    st.metric(
        "📊 Average Marks",
        f"{average_marks:.1f}%"
    )

with col3:
    st.metric(
        "📚 Courses",
        course_count
    )


st.divider()


# =====================================================
# COURSE PERFORMANCE
# =====================================================

st.subheader("📚 Course Performance")


courses = conn.execute("""
    SELECT id, name
    FROM courses
""").fetchall()


for course_id, course_name in courses:

    # Latest attendance
    attendance_result = conn.execute("""
        SELECT percentage
        FROM attendance
        WHERE student_id = ?
        AND course_id = ?
        ORDER BY id DESC
        LIMIT 1
    """, (student_id, course_id)).fetchone()


    # Latest exam mark
    exam_result = conn.execute("""
        SELECT exam_marks.marks
        FROM exam_marks
        JOIN exams
        ON exam_marks.exam_id = exams.id
        WHERE exam_marks.student_id = ?
        AND exams.course_id = ?
        ORDER BY exam_marks.id DESC
        LIMIT 1
    """, (student_id, course_id)).fetchone()


    if attendance_result:
        att_text = f"{attendance_result[0]:.1f}%"
    else:
        att_text = "Not recorded"


    if exam_result:
        mark_text = f"{exam_result[0]:.1f}%"
    else:
        mark_text = "Not published"


    st.markdown(f"### {course_name}")

    col1, col2 = st.columns(2)

    with col1:
        st.write(f"📅 Attendance: **{att_text}**")

    with col2:
        st.write(f"📊 Latest Exam Mark: **{mark_text}**")


st.divider()


# =====================================================
# ASSIGNMENTS
# =====================================================

st.subheader("📝 My Assignments")


assignments = conn.execute("""
    SELECT
        assignments.id,
        assignments.title,
        assignments.due_date,
        courses.name
    FROM assignments
    JOIN courses
    ON assignments.course_id = courses.id
    ORDER BY assignments.due_date
""").fetchall()


if assignments:

    for assignment_id, title, due_date, course_name in assignments:

        st.markdown(f"### 📝 {title}")

        st.write(
            f"📚 Course: **{course_name}**"
        )

        st.write(
            f"📅 Due Date: **{due_date}**"
        )


        submitted = conn.execute("""
            SELECT status
            FROM submissions
            WHERE student_id = ?
            AND assignment_id = ?
            LIMIT 1
        """, (
            student_id,
            assignment_id
        )).fetchone()


        if submitted:

            st.success("✅ Submitted")

        else:

            with st.expander("Submit Assignment"):

                submission_text = st.text_area(
                    "Enter your submission",
                    key=f"submission_{assignment_id}"
                )


                if st.button(
                    "Submit Assignment",
                    key=f"submit_{assignment_id}"
                ):

                    if submission_text.strip():

                        conn.execute("""
                            INSERT INTO submissions
                            (
                                student_id,
                                assignment_id,
                                submission_text,
                                status
                            )
                            VALUES (?, ?, ?, ?)
                        """, (
                            student_id,
                            assignment_id,
                            submission_text,
                            "Submitted"
                        ))

                        conn.commit()

                        st.success(
                            "🎉 Assignment submitted successfully!"
                        )

                        st.rerun()

                    else:

                        st.warning(
                            "Please enter your submission."
                        )

else:

    st.info("No assignments available yet.")


st.divider()


# =====================================================
# EXAMINATIONS & RESULTS
# =====================================================

st.subheader("🧾 Examinations & Results")


exams = conn.execute("""
    SELECT
        exams.id,
        exams.exam_name,
        courses.name
    FROM exams
    JOIN courses
    ON exams.course_id = courses.id
    ORDER BY exams.id DESC
""").fetchall()


if exams:

    for exam_id, exam_name, course_name in exams:

        st.markdown(f"### 📝 {exam_name}")

        st.write(
            f"📚 Course: **{course_name}**"
        )


        result = conn.execute("""
            SELECT marks
            FROM exam_marks
            WHERE student_id = ?
            AND exam_id = ?
            ORDER BY id DESC
            LIMIT 1
        """, (
            student_id,
            exam_id
        )).fetchone()


        if result:

            mark = result[0]


            if mark >= 75:
                grade = "A"

            elif mark >= 60:
                grade = "B"

            elif mark >= 50:
                grade = "C"

            elif mark >= 40:
                grade = "D"

            else:
                grade = "F"


            col1, col2 = st.columns(2)

            with col1:
                st.metric(
                    "Marks",
                    f"{mark:.1f}%"
                )

            with col2:
                st.metric(
                    "Grade",
                    grade
                )

        else:

            st.warning(
                "⏳ Result not published yet."
            )

else:

    st.info(
        "No examinations available yet."
    )


st.divider()


# =====================================================
# ACADEMIC PROGRESS
# =====================================================

st.subheader("📈 Academic Progress")


progress_data = conn.execute("""
    SELECT
        courses.name,
        marks.marks
    FROM courses
    JOIN marks
    ON courses.id = marks.course_id
    WHERE marks.student_id = ?
    AND marks.id IN (
        SELECT MAX(id)
        FROM marks
        WHERE student_id = ?
        GROUP BY course_id
    )
""", (
    student_id,
    student_id
)).fetchall()


if progress_data:

    df = pd.DataFrame(
        progress_data,
        columns=[
            "Course",
            "Marks"
        ]
    )


    fig = px.bar(
        df,
        x="Course",
        y="Marks",
        title="Course-wise Academic Performance",
        range_y=[0, 100]
    )


    st.plotly_chart(
        fig,
        use_container_width=True
    )

else:

    st.info(
        "No performance data available yet."
    )


st.divider()


# =====================================================
# AI ACADEMIC INTELLIGENCE
# =====================================================

st.subheader("🤖 AI Academic Intelligence")


# Get real data from SQLite
ai_data = get_student_ai_data(student_id)

# Add student name
ai_data["name"] = name


# Run AI analysis
ai_result = analyze_student(ai_data)


# =====================================================
# HEALTH SCORE + RISK
# =====================================================

health_score = ai_result["health_score"]
risk = ai_result["risk"]


col1, col2 = st.columns(2)


with col1:

    st.metric(
        "🧠 Academic Health Score",
        f"{health_score}/100"
    )


with col2:

    if risk == "HIGH":

        st.error(
            f"🔴 Risk Level: {risk}"
        )

    elif risk == "MEDIUM":

        st.warning(
            f"🟠 Risk Level: {risk}"
        )

    else:

        st.success(
            f"🟢 Risk Level: {risk}"
        )


# =====================================================
# WEAK SUBJECTS
# =====================================================

st.markdown("### 📚 Weak Subjects")


weak_subjects = ai_result["weak_subjects"]


if weak_subjects:

    for item in weak_subjects:

        st.warning(
            f"⚠️ {item['subject']}: "
            f"{item['score']}%"
        )

else:

    st.success(
        "✅ No weak subjects detected."
    )


# =====================================================
# PERSONALIZED RECOMMENDATIONS
# =====================================================

st.markdown(
    "### 💡 Personalized Recommendations"
)


for recommendation in ai_result["recommendations"]:

    st.info(
        f"💡 {recommendation}"
    )


# =====================================================
# 7-DAY RECOVERY PLAN
# =====================================================

st.markdown(
    "### 📅 7-Day Personalized Recovery Plan"
)


recovery_plan = generate_recovery_plan(ai_data)


for day in recovery_plan:

    with st.expander(
        f"Day {day['day']}"
    ):

        for task in day["tasks"]:

            st.write(
                f"✅ {task}"
            )


# =====================================================
# CLOSE DATABASE
# =====================================================

conn.close()