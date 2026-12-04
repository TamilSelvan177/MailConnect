# MailConnect 📧

MailConnect is a simple email-sending web application built using Python and Streamlit.

## Features
- Send emails directly through a web interface.
- Enter receiver email addresses.
- Add custom email subjects and messages.
- Gmail SMTP integration.
- Secure credential management using environment variables.

## Technologies Used
- Python
- Streamlit
- SMTP
- Python-dotenv

## Installation

1. Clone the repository:
   ```bash
   git clone https://github.com/TamilSelvan177/MailConnect.git
   ```

2. Navigate to the project directory:
   ```bash
   cd MailConnect
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

4. Create a `.env` file using `.env.example` and enter your Gmail credentials.

5. Run the application:
   ```bash
   streamlit run app.py
   ```

## Security
Email credentials are stored in environment variables and should never be committed to GitHub.

## Author
Your Name