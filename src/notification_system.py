import smtplib
from email.mime.text import MIMEText
import requests
from .role_management import RoleManager

class NotificationSystem:
    def __init__(self, user_role="admin"):
        self.role_manager = RoleManager()
        self.user_role = user_role

    def send_email_alert(self, recipient_email, subject, message):
        if not self.role_manager.has_permission(self.user_role, "send_email_alert"):
            print(f"Permission denied: Your role ({self.user_role}) does not have permission to send email alerts.")
            return False

        print(f"Attempting to send email to {recipient_email} with subject: {subject}")
        try:
            # Dummy implementation for sending email
            # In a real scenario, you would configure SMTP server details
            # with smtplib.SMTP('smtp.example.com', 587) as server:
            #     server.starttls()
            #     server.login('your_email@example.com', 'your_password')
            #     msg = MIMEText(message)
            #     msg['Subject'] = subject
            #     msg['From'] = 'your_email@example.com'
            #     msg['To'] = recipient_email
            #     server.send_message(msg)
            print(f"Email alert sent successfully to {recipient_email} (dummy).")
            return True
        except Exception as e:
            print(f"Error sending email alert: {e}")
            return False

    def send_slack_alert(self, webhook_url, message):
        if not self.role_manager.has_permission(self.user_role, "send_slack_alert"):
            print(f"Permission denied: Your role ({self.user_role}) does not have permission to send Slack alerts.")
            return False

        print(f"Attempting to send Slack alert to webhook: {webhook_url}")
        try:
            # Dummy implementation for sending Slack message
            # payload = {"text": message}
            # response = requests.post(webhook_url, json=payload)
            # response.raise_for_status()
            print(f"Slack alert sent successfully (dummy).")
            return True
        except Exception as e:
            print(f"Error sending Slack alert: {e}")
            return False