import datetime

class AuditTrail:
    def __init__(self, log_file="iam_audit.log"):
        self.log_file = log_file

    def log_event(self, event_type, user, details):
        timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        log_entry = f"[{timestamp}] [{event_type}] User: {user} - Details: {details}\n"
        with open(self.log_file, "a") as f:
            f.write(log_entry)
        print(f"Audit event logged: {log_entry.strip()}")

    def log_user_creation(self, admin_user, new_username, status):
        details = f"Created user {new_username}. Status: {status}"
        self.log_event("USER_CREATION", admin_user, details)

    def log_user_modification(self, admin_user, username, changes, status):
        details = f"Modified user {username}. Changes: {changes}. Status: {status}"
        self.log_event("USER_MODIFICATION", admin_user, details)

    def log_user_deletion(self, admin_user, username, status):
        details = f"Deleted user {username}. Status: {status}"
        self.log_event("USER_DELETION", admin_user, details)

    def log_group_membership_change(self, admin_user, username, group_name, action, status):
        details = f"{action.capitalize()} user {username} to/from group {group_name}. Status: {status}"
        self.log_event("GROUP_MEMBERSHIP_CHANGE", admin_user, details)

    def log_password_reset(self, admin_user, username, status):
        details = f"Reset password for user {username}. Status: {status}"
        self.log_event("PASSWORD_RESET", admin_user, details)

    def log_account_unlock(self, admin_user, username, status):
        details = f"Unlocked account for user {username}. Status: {status}"
        self.log_event("ACCOUNT_UNLOCK", admin_user, details)

    def log_folder_permission_change(self, admin_user, folder_path, username, permission_type, action, status):
        details = f"{action.capitalize()} {permission_type} permissions for {username} on {folder_path}. Status: {status}"
        self.log_event("FOLDER_PERMISSION_CHANGE", admin_user, details)

    def log_servicenow_request(self, admin_user, request_id, action, status, details=""):
        log_details = f"ServiceNow Request {request_id} - Action: {action}. Status: {status}. {details}"
        self.log_event("SERVICENOW_REQUEST", admin_user, log_details)