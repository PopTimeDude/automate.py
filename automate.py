# automate.py

import requests
from bs4 import BeautifulSoup
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
import os

# --- Configuration ---
# Replace with your email credentials and recipient email
# For security, consider using environment variables or a secure configuration file
SENDER_EMAIL = 'your_email@gmail.com'
SENDER_PASSWORD = 'your_app_password' # Use an app password if using Gmail
RECIPIENT_EMAIL = 'recipient_email@example.com' 

# Replace with the URL you want to monitor
URL_TO_MONITOR = 'https://example-news-site.com'

# Replace with a unique string or pattern found on the page when the update occurs
TARGET_STRING = 'New Article Title'

def send_email(subject, body):
    
    """Sends an email notification."""
    msg = MIMEMultipart()
    msg['From'] = SENDER_EMAIL
    msg['To'] = RECIPIENT_EMAIL
    msg['Subject'] = subject
    msg.attach(MIMEText(body, 'plain'))

    try:
        
        # For Gmail, use 'smtp.gmail.com' and port 587
        server = smtplib.SMTP('smtp.gmail.com', 587)
        server.starttls()
        server.login(SENDER_EMAIL, SENDER_PASSWORD)
        text = msg.as_string()
        server.sendmail(SENDER_EMAIL, RECIPIENT_EMAIL, text)
        server.quit()
        print(f"Email sent successfully to {RECIPIENT_EMAIL}!")
    
    except Exception as e:
        print(f"Error sending email: {e}")

def check_website_update():
    """Checks a website for a specific string and sends an email if found."""
    
    try:
        response = requests.get(URL_TO_MONITOR, timeout=10)
        response.raise_for_status() # Raise an exception for bad status codes

        soup = BeautifulSoup(response.content, 'html.parser')
        
        # Check if the target string is in the entire page text content
        if TARGET_STRING in soup.get_text():
            subject = "Website Update Alert!"
            body = f"The target string '{TARGET_STRING}' was found on {URL_TO_MONITOR}.\n\nTime to check the site!"
            print("Target string found. Sending email notification...")
            send_email(subject, body)
        
        else:
            print(f"Target string '{TARGET_STRING}' not found. No update detected.")

    except requests.exceptions.RequestException as e:
        print(f"Error accessing the website: {e}")

if __name__ == "__main__":
    print(f"Starting website monitor for: {URL_TO_MONITOR}")
    check_website_update()

