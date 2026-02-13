import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

def send_email(subject, body, to_email):
    """
    Send an email with the specified subject and body to the given email address.
    
    Parameters:
    - subject: Subject of the email
    - body: Body content of the email
    - to_email: Recipient's email address
    """
    # SMTP server configuration
    smtp_server = 'smtp.example.com'  # Replace with your SMTP server
    smtp_port = 587  # For TLS
    smtp_user = 'aaronotu99@gmail.com'  
    smtp_password = "qvct qpim grrp fmyd" 

    # Create the email message
    msg = MIMEMultipart()
    msg['From'] = smtp_user
    msg['To'] = to_email
    msg['Subject'] = subject

    # Attach the email body
    msg.attach(MIMEText(body, 'plain'))

    try:
        # Connect to the SMTP server and send the email
        with smtplib.SMTP(smtp_server, smtp_port) as server:
            server.starttls()  # Upgrade the connection to a secure encrypted SSL/TLS connection
            server.login(smtp_user, smtp_password)
            server.send_message(msg)
            print("Email sent successfully!")
    except Exception as e:
        print(f"Failed to send email: {e}")

# Example usage
# send_email("Test Subject", "This is a test email body.", "recipient@example.com")
