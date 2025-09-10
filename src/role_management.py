class RoleManager:
    def __init__(self):
        self.roles = {
            "admin": {
                "permissions": [
                    "create_user", "modify_user", "delete_user",
                    "add_user_to_group", "remove_user_from_group",
                    "reset_password", "unlock_account",
                    "manage_folder_permissions",
                    "get_pending_requests", "update_ticket_status",
                    "generate_report", "export_report",
                    "send_email_alert", "send_slack_alert"
                ]
            },
            "helpdesk": {
                "permissions": [
                    "reset_password", "unlock_account",
                    "get_pending_requests", "update_ticket_status"
                ]
            },
            "auditor": {
                "permissions": [
                    "generate_report", "export_report"
                ]
            }
        }

    def has_permission(self, role, permission):
        if role in self.roles:
            return permission in self.roles[role]["permissions"]
        return False

    def get_permissions(self, role):
        if role in self.roles:
            return self.roles[role]["permissions"]
        return []