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
    try:
        email = EmailMessage()  # Create an EmailMessage object
        email["From"] = EMAIL_ADDRESS # Set the sender's email address
        email["To"] = to_email # Set the receiver's email address
        email["Subject"] = subject # Set the subject of the email
        email.set_content(message) # Set the content of the email

        # Connect to the SMTP server and send the email
        with smtplib.SMTP("smtp.gmail.com", 587) as server:
            server.starttls() # Upgrade the connection to a secure encrypted SSL/TLS connection
            server.login(EMAIL_ADDRESS, EMAIL_PASSWORD)  # Log in to the SMTP server using the sender's email address and password
            server.send_message(email)  # Send the email message

        st.success("Email Sent Successfully!")

    except Exception as e:
        st.error(str(e))