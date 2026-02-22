"""
Sends alert email using smtplib and email.message.
"""

import smtplib
from email.message import EmailMessage


def send_email(
    smtp_server,
    smtp_port,
    sender_email,
    app_password,
    receiver_email,
    subject,
    body,
):
    """
    Build and send an email message.
    """
    msg = EmailMessage()
    msg["Subject"] = subject
    msg["From"] = sender_email
    msg["To"] = receiver_email
    msg.set_content(body)

    with smtplib.SMTP(smtp_server, smtp_port) as server:
        server.starttls()
        server.login(sender_email, app_password)
        server.send_message(msg)
