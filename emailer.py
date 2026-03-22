import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
import os
import datetime

def send_email(html_content):
    """Sends the formatted HTML digest using SMTP."""
    smtp_server = os.getenv("SMTP_SERVER", "smtp.gmail.com")
    smtp_port = int(os.getenv("SMTP_PORT", 465))
    sender_email = os.getenv("SENDER_EMAIL")
    sender_password = os.getenv("SENDER_PASSWORD")
    receiver_email = os.getenv("RECEIVER_EMAIL")
    
    if not sender_email or not sender_password or not receiver_email:
        raise ValueError("Email credentials (SENDER_EMAIL, SENDER_PASSWORD, RECEIVER_EMAIL) are not fully set up in the environment.")

    print(f"[{datetime.datetime.now()}] Preparing email to {receiver_email}...")

    msg = MIMEMultipart('alternative')
    msg['Subject'] = f"🚀 AI News Digest & Future Impacts - {datetime.date.today()}"
    msg['From'] = sender_email
    msg['To'] = receiver_email

    # Attach the HTML content produced by the AI
    html_part = MIMEText(html_content, 'html')
    msg.attach(html_part)

    print(f"[{datetime.datetime.now()}] Connecting to SMTP server {smtp_server}:{smtp_port}...")
    try:
        if smtp_port == 465:
            # SSL
            server = smtplib.SMTP_SSL(smtp_server, smtp_port)
        else:
            # TLS
            server = smtplib.SMTP(smtp_server, smtp_port)
            server.starttls()
            
        server.login(sender_email, sender_password)
        server.send_message(msg)
        server.quit()
        print(f"[{datetime.datetime.now()}] Email sent successfully!")
    except Exception as e:
        print(f"[{datetime.datetime.now()}] Failed to send email: {e}")
        raise
