import smtplib
import os

from email.mime.text import MIMEText

from email.mime.multipart import MIMEMultipart

# =========================================
# SEND EMAIL FUNCTION
# =========================================

def send_email(

    subject,

    body,

    receiver_email
):

    # =========================================
    # GMAIL DETAILS
    # =========================================

    sender_email = os.getenv("MAIL_USERNAME")

    app_password = os.getenv("MAIL_APP_PASSWORD")

    if not sender_email or not app_password:
        print("Email is not configured. Set MAIL_USERNAME and MAIL_APP_PASSWORD.")
        return

    # =========================================
    # CREATE MESSAGE
    # =========================================

    msg = MIMEMultipart()

    msg["From"] = sender_email

    msg["To"] = receiver_email

    msg["Subject"] = subject

    msg.attach(

        MIMEText(
            body,
            "plain"
        )
    )

    try:

        # =========================================
        # CONNECT SMTP
        # =========================================

        server = smtplib.SMTP(

            "smtp.gmail.com",

            587
        )

        server.starttls()

        # =========================================
        # LOGIN
        # =========================================

        server.login(

            sender_email,

            app_password
        )

        # =========================================
        # SEND EMAIL
        # =========================================

        server.send_message(msg)

        # =========================================
        # CLOSE SERVER
        # =========================================

        server.quit()

        print(

            "✅ Email Sent Successfully!"
        )

    except Exception as e:

        print(

            "❌ Email Error:",

            e
        )