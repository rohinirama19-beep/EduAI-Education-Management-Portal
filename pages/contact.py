import streamlit as st

st.title("📞 Contact Us")

st.write(
    "Have a question or need help with EduAI? "
    "Send us a message."
)

st.divider()

col1, col2 = st.columns(2)

with col1:
    st.subheader("📍 Contact Information")

    st.write("🏫 EduAI Academic Support")
    st.write("📧 Email: support@eduai.com")
    st.write("📞 Phone: +91 98765 43210")
    st.write("🕘 Support: Monday – Friday, 9 AM – 5 PM")

with col2:
    st.subheader("✉️ Send a Message")

    name = st.text_input("Your Name")
    email = st.text_input("Your Email")
    message = st.text_area("Your Message")

    if st.button("Send Message"):

        if name and email and message:
            st.success(
                "✅ Your message has been submitted successfully!"
            )
        else:
            st.warning(
                "Please fill in all the fields."
            )

st.divider()

st.info(
    "💡 For technical issues during the hackathon, "
    "contact the hackathon coordinator immediately."
)