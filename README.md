# IAM Automation with ServiceNow & Active Directory

This project provides an automated solution for managing Identity and Access Management (IAM) operations by integrating with ServiceNow for request management and Active Directory for user and group provisioning.

## Features

- **ServiceNow Integration**: Pulls pending access/provisioning requests and updates ticket statuses.
- **Active Directory Automation**: Automates user account creation, modification, deletion, group membership management, password resets, and account unlocking.
- **Windows Server & Shared Folder Permissions**: Manages permissions on Windows Servers and shared folders.
- **Reporting Module**: Generates daily/weekly reports on new accounts, deactivated accounts, group changes, and failed requests.
- **Export Functionality**: Exports reports in CSV/PDF formats.
- **Error Handling**: Implements retry mechanisms for failed API calls and AD operations.
- **Notification System**: Sends Email/Slack alerts for critical failures.
- **Secure API Authentication**: Ensures secure authentication with ServiceNow.
- **Audit Trails**: Maintains audit logs for all IAM operations.
- **Role-Based Access Control**: Implements role-based access for administrators.

## Setup Guide

### Prerequisites

- Python 3.x
- Access to a ServiceNow instance with appropriate API access.
- Access to an Active Directory domain with administrative privileges.
- Windows machine with PowerShell and WinRM configured for remote folder permission management (if applicable).

### Installation

1.  **Clone the repository:**

    ```bash
    git clone <repository_url>
    cd "IAM Automation with ServiceNow & Active Directory"
    ```

2.  **Create a virtual environment (recommended):**

    ```bash
    python -m venv venv
    .\venv\Scripts\activate  # On Windows
    # source venv/bin/activate  # On macOS/Linux
    ```

3.  **Install dependencies:**

    ```bash
    pip install -r src/requirements.txt
    ```

### Configuration

Before running the application, you need to configure the following:

1.  **ServiceNow API Credentials:**

    Open `src/servicenow_api.py` and update the `ServiceNowAPI` class initialization with your ServiceNow instance URL and authentication details (username/password or API key).

    ```python
    # Example for username/password
    # self.session.auth = ("your_username", "your_password")

    # Example for API Key
    # self.session.headers.update({"Authorization": f"Bearer your_api_key"})
    ```

2.  **Active Directory Connection:**

    The `pyad` library typically uses the credentials of the user running the script. Ensure the user has the necessary permissions in Active Directory. For specific configurations, refer to the `pyad` documentation.

3.  **Notification System:**

    If you plan to use email or Slack notifications, configure the `NotificationSystem` class in `src/notification_system.py` with your SMTP server details for email or Slack webhook URLs.

4.  **Audit Trail:**

    The `AuditTrail` class in `src/audit_trail.py` logs events to `iam_audit.log` by default. You can modify the `log_file` parameter during initialization if you want a different log file or path.

5.  **Role-Based Access Control:**

    The `RoleManager` class in `src/role_management.py` defines the roles and their permissions. You can customize these roles and permissions to fit your organization's requirements.

## Usage

Once configured, you can use the various modules to perform IAM operations. Here's a basic example of how you might use the classes:

```python
from src.servicenow_api import ServiceNowAPI
from src.ad_automation import ADAutomation
from src.reporting import IAMReporter
from src.notification_system import NotificationSystem
from src.audit_trail import AuditTrail

# Initialize classes (replace with your actual credentials/configs)
servicenow_api = ServiceNowAPI(instance_url="https://your_instance.service-now.com", username="your_username", password="your_password", user_role="admin")
ad_automation = ADAutomation(user_role="admin")
reporter = IAMReporter(user_role="admin")
notifier = NotificationSystem(user_role="admin")
audit = AuditTrail()

# Example Usage:

# 1. Pull pending requests from ServiceNow
pending_requests = servicenow_api.get_pending_requests()
print("Pending ServiceNow Requests:", pending_requests)

# 2. Create a user in Active Directory (if permission allows)
# if ad_automation.create_user("testuser", "Password123!", "OU=Users,DC=yourdomain,DC=com"):
#     audit.log_user_creation("admin_user", "testuser", "success")

# 3. Generate a report
new_accounts_report = reporter.generate_report("new_accounts")
if new_accounts_report is not None:
    reporter.export_report(new_accounts_report, "csv", "new_accounts_report")

# 4. Send a notification
# notifier.send_email_alert("admin@example.com", "IAM Alert", "A critical IAM operation failed.")

# 5. Update ServiceNow ticket status
# servicenow_api.update_ticket_status("REQ001", "closed_complete", "User account created.")
# audit.log_servicenow_request("admin_user", "REQ001", "update_status", "success")
```

## Contributing

Feel free to contribute to this project by submitting issues or pull requests.

## License

This project is licensed under the MIT License.