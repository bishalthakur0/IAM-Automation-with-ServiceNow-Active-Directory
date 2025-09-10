import unittest
from unittest.mock import patch, MagicMock
from src.reporting import IAMReporter
from src.role_management import RoleManager

class TestIAMReporter(unittest.TestCase):
    def setUp(self):
        self.user_role = "admin"
        self.reporter = IAMReporter(user_role=self.user_role)

    @patch('src.role_management.RoleManager.has_permission')
    def test_generate_report_permission_denied(self, mock_has_permission):
        mock_has_permission.return_value = False
        report = self.reporter.generate_report("new_accounts")
        mock_has_permission.assert_called_once_with(self.user_role, "generate_reports")
        self.assertIsNone(report)

    @patch('src.role_management.RoleManager.has_permission')
    def test_export_report_permission_denied(self, mock_has_permission):
        mock_has_permission.return_value = False
        result = self.reporter.export_report({"data": "some_data"}, "csv", "test_report")
        mock_has_permission.assert_called_once_with(self.user_role, "export_reports")
        self.assertFalse(result)

    @patch('src.role_management.RoleManager.has_permission')
    def test_export_report_csv_success(self, mock_has_permission):
        mock_has_permission.return_value = True
        mock_report_data = MagicMock()
        mock_report_data.to_csv = MagicMock()
        
        result = self.reporter.export_report(mock_report_data, "csv", "test_report")
        
        mock_has_permission.assert_called_once_with(self.user_role, "export_reports")
        mock_report_data.to_csv.assert_called_once_with("test_report.csv", index=False)
        self.assertTrue(result)

    @patch('src.role_management.RoleManager.has_permission')
    @patch('builtins.open')
    def test_export_report_pdf_success(self, mock_open, mock_has_permission):
        mock_has_permission.return_value = True
        mock_report_data = MagicMock()
        mock_report_data.to_string.return_value = "Test Dataframe String"
        
        result = self.reporter.export_report(mock_report_data, "pdf", "test_report")
        
        mock_has_permission.assert_called_once_with(self.user_role, "export_reports")
        self.assertTrue(result)

if __name__ == '__main__':
    unittest.main()