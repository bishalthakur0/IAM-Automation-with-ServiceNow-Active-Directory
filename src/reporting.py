import pandas as pd
from .role_management import RoleManager

class IAMReporter:
    def __init__(self, user_role="admin"):
        self.reports = {
            "new_accounts": [],
            "deactivated_accounts": [],
            "group_membership_changes": [],
            "failed_duplicate_requests": []
        }
        self.role_manager = RoleManager()
        self.user_role = user_role

    def generate_report(self, report_type):
        if not self.role_manager.has_permission(self.user_role, "generate_reports"):
            print(f"Permission denied: Your role ({self.user_role}) does not have permission to generate reports.")
            return None

        if report_type not in self.reports:
            print(f"Error: Report type '{report_type}' not recognized.")
            return None

        # Dummy data for demonstration
        if report_type == "new_accounts":
            self.reports["new_accounts"].append({"date": "2023-10-26", "username": "john.doe", "status": "created"})
            self.reports["new_accounts"].append({"date": "2023-10-26", "username": "jane.smith", "status": "created"})
        elif report_type == "deactivated_accounts":
            self.reports["deactivated_accounts"].append({"date": "2023-10-25", "username": "old.user", "status": "deactivated"})
        elif report_type == "group_membership_changes":
            self.reports["group_membership_changes"].append({"date": "2023-10-26", "username": "john.doe", "group": "Admins", "change": "added"})
        elif report_type == "failed_duplicate_requests":
            self.reports["failed_duplicate_requests"].append({"date": "2023-10-26", "request_id": "REQ001", "error": "Duplicate user"})

        df = pd.DataFrame(self.reports[report_type])
        print(f"Generating {report_type} report:")
        print(df.to_string())
        return df

    def add_entry(self, report_type, entry_data):
        if report_type in self.reports:
            self.reports[report_type].append(entry_data)
            print(f"Added entry to {report_type} report.")
        else:
            print(f"Error: Report type '{report_type}' not recognized.")

    def export_report(self, dataframe, format_type, filename):
        if not self.role_manager.has_permission(self.user_role, "export_reports"):
            print(f"Permission denied: Your role ({self.user_role}) does not have permission to export reports.")
            return

        if format_type == "csv":
            dataframe.to_csv(f"{filename}.csv", index=False)
            print(f"Report exported to {filename}.csv")
            return True
        elif format_type == "pdf":
            from reportlab.lib.pagesizes import letter
            from reportlab.pdfgen import canvas
            c = canvas.Canvas(f"{filename}.pdf", pagesize=letter)
            textobject = c.beginText()
            textobject.setTextOrigin(50, 750)
            for line in dataframe.to_string().split('\n'):
                textobject.textLine(line)
            c.drawText(textobject)
            c.save()
            print(f"Report exported to {filename}.pdf")
            return True
        else:
            print(f"Error: Unsupported format type '{format_type}'.")