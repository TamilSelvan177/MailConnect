import streamlit as st
import smtplib
import os
from email.message import EmailMessage
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Get email credentials from environment variables
EMAIL_ADDRESS = os.getenv("EMAIL_ADDRESS")
EMAIL_PASSWORD = os.getenv("EMAIL_PASSWORD")

st.title("📧 MailConnect")

to_email = st.text_input("Receiver Email")
subject = st.text_input("Subject")
message = st.text_area("Message")

if st.button("Send Email"):
    # Validate email inputs
    if not to_email or not subject or not message:
        st.error("Please fill in all fields.")
    try:
        # Create the email message
        email = EmailMessage()
        email["From"] = EMAIL_ADDRESS
        email["To"] = to_email
        email["Subject"] = subject
        email.set_content(message)

        with smtplib.SMTP("smtp.gmail.com", 587) as server:
            server.starttls()
            server.login(EMAIL_ADDRESS, EMAIL_PASSWORD)
            server.send_message(email)

        st.success("Email Sent Successfully!")

    except Exception as e:
        st.error(str(e))