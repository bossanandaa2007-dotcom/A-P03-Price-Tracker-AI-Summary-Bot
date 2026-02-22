"""
Email sender module:
- Sends plain text email alerts using smtplib
"""

import smtplib
from email.mime.text import MIMEText


def send_email_alert(
    smtp_server,
    smtp_port,
    sender_email,
    sender_password,
    recipient_email,
    subject,
    body,
):
    """
    Send an email alert.
    """
    message = MIMEText(body, "plain", "utf-8")
    message["Subject"] = subject
    message["From"] = sender_email
    message["To"] = recipient_email

    with smtplib.SMTP(smtp_server, smtp_port) as server:
        server.starttls()
        server.login(sender_email, sender_password)
        server.sendmail(sender_email, [recipient_email], message.as_string())
