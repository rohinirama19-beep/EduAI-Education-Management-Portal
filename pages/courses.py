import streamlit as st
import sqlite3

st.title("📚 Courses")

st.write("Explore available courses and find the right course for you.")

conn = sqlite3.connect("data/education.db")

courses = conn.execute("""
    SELECT id, name, code
    FROM courses
    ORDER BY name
""").fetchall()

# Search
st.subheader("🔎 Search Courses")

search = st.text_input(
    "Search by course name or code",
    placeholder="Example: Python or CS203"
)

# Filter
filtered_courses = []

for course in courses:

    course_id, name, code = course

    if (
        search.lower() in name.lower()
        or search.lower() in code.lower()
    ):
        filtered_courses.append(course)

st.write(f"**{len(filtered_courses)} course(s) found**")

st.divider()

# Course cards
if filtered_courses:

    for course_id, name, code in filtered_courses:

        with st.container(border=True):

            st.subheader(f"📘 {name}")

            st.write(f"**Course Code:** {code}")

            if st.button(
                "View Course Details",
                key=f"course_{course_id}"
            ):

                st.session_state["selected_course"] = course_id
                st.rerun()

else:

    st.warning("No courses found.")

# Course details
if "selected_course" in st.session_state:

    course_id = st.session_state["selected_course"]

    course = conn.execute("""
        SELECT name, code
        FROM courses
        WHERE id = ?
    """, (course_id,)).fetchone()

    if course:

        st.divider()

        st.subheader("📖 Course Details")

        st.write(f"### 📘 {course[0]}")
        st.write(f"**Course Code:** {course[1]}")

        st.write(
            "This course is part of the EduAI academic curriculum."
        )

        st.info(
            "Students can access course information, "
            "assignments, examinations and academic activities."
        )

        if st.button("Clear Course Selection"):
            del st.session_state["selected_course"]
            st.rerun()

conn.close()
