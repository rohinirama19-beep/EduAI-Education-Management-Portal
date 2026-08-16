import streamlit as st

st.title("🔐 EduAI Login")
st.write("Login to access your academic portal")

role = st.selectbox(
    "Select Role",
    ["Student", "Teacher", "Admin"]
)

username = st.text_input("Username")
password = st.text_input(
    "Password",
    type="password"
)

if st.button("Login", use_container_width=True):

    users = {
        "Student": ("student", "1234"),
        "Teacher": ("teacher", "1234"),
        "Admin": ("admin", "1234")
    }

    correct_username, correct_password = users[role]

    if (
        username == correct_username
        and password == correct_password
    ):

        # Store login information
        st.session_state["logged_in"] = True
        st.session_state["role"] = role
        st.session_state["username"] = username

        st.success(
            f"Login successful! Welcome, {role}."
        )

        if role == "Student":
            st.switch_page("pages/student.py")

        elif role == "Teacher":
            st.switch_page("pages/teacher.py")

        elif role == "Admin":
            st.switch_page("pages/admin.py")

    else:
        st.error("❌ Invalid username or password")