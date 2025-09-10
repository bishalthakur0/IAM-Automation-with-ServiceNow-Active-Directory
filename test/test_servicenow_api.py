import unittest
from unittest.mock import patch, MagicMock
import requests
from src.servicenow_api import ServiceNowAPI
from src.role_management import RoleManager

class TestServiceNowAPI(unittest.TestCase):
    def setUp(self):
        self.instance_url = "https://your_instance.service-now.com"
        self.username = "test_user"
        self.password = "test_password"
        self.api_key = "test_api_key"
        self.user_role = "admin"
        self.role_manager = RoleManager()

    @patch('requests.Session')
    def test_init_with_username_password(self, mock_session):
        mock_session_instance = mock_session.return_value
        mock_session_instance.headers = MagicMock()
        api = ServiceNowAPI(self.instance_url, username=self.username, password=self.password, user_role=self.user_role)
        mock_session.assert_called_once()
        self.assertEqual(api.instance_url, self.instance_url)
        self.assertEqual(api.user_role, self.user_role)
        self.assertIsInstance(api.role_manager, RoleManager)
        self.assertEqual(mock_session_instance.auth, (self.username, self.password))
        mock_session_instance.headers.update.assert_called_once_with({'Content-Type': 'application/json', 'Accept': 'application/json'})

    @patch('requests.Session')
    def test_init_with_api_key(self, mock_session):
        mock_session_instance = mock_session.return_value
        mock_session_instance.headers = MagicMock()
        api = ServiceNowAPI(self.instance_url, api_key=self.api_key, user_role=self.user_role)
        mock_session.assert_called_once()
        self.assertEqual(api.instance_url, self.instance_url)
        self.assertEqual(api.user_role, self.user_role)
        self.assertIsInstance(api.role_manager, RoleManager)
        mock_session_instance.headers.update.assert_called_once_with({'Authorization': f"Bearer {self.api_key}", 'Content-Type': 'application/json', 'Accept': 'application/json'})

    def test_init_no_credentials(self):
        with self.assertRaises(ValueError):
            ServiceNowAPI(self.instance_url, user_role=self.user_role)

    @patch('src.role_management.RoleManager.has_permission')
    @patch('requests.Session.request')
    def test_make_request_success(self, mock_request, mock_has_permission):
        mock_has_permission.return_value = True
        mock_response = MagicMock()
        mock_response.status_code = 200
        mock_response.json.return_value = {"result": "success"}
        mock_request.return_value = mock_response

        api = ServiceNowAPI(self.instance_url, api_key=self.api_key, user_role=self.user_role)
        result = api._make_request("GET", "/api/now/table/incident", permission_needed="read_incidents")

        mock_has_permission.assert_called_once_with(self.user_role, "read_incidents")
        mock_request.assert_called_once_with("GET", f"{self.instance_url}/api/now/table/incident", timeout=10)
        self.assertEqual(result.json(), {"result": "success"})

    @patch('src.role_management.RoleManager.has_permission')
    def test_make_request_permission_denied(self, mock_has_permission):
        mock_has_permission.return_value = False

        api = ServiceNowAPI(self.instance_url, api_key=self.api_key, user_role=self.user_role)
        result = api._make_request("GET", "/api/now/table/incident", permission_needed="read_incidents")

        mock_has_permission.assert_called_once_with(self.user_role, "read_incidents")
        self.assertIsNone(result)

    @patch('src.role_management.RoleManager.has_permission')
    @patch('requests.Session.request')
    def test_make_request_http_error(self, mock_request, mock_has_permission):
        mock_has_permission.return_value = True
        mock_request.side_effect = requests.exceptions.HTTPError("Bad Request")
    
        api = ServiceNowAPI(self.instance_url, api_key=self.api_key, user_role=self.user_role)
        result = api._make_request("GET", "/api/now/table/incident", permission_needed="read_incidents")
    
        mock_has_permission.assert_called_once_with(self.user_role, "read_incidents")
        mock_request.assert_called_once_with("GET", f"{self.instance_url}/api/now/table/incident", timeout=10)
        self.assertIsNone(result)
    
    @patch('src.role_management.RoleManager.has_permission')
    @patch('requests.Session.request')
    def test_make_request_connection_error(self, mock_request, mock_has_permission):
        mock_has_permission.return_value = True
        mock_request.side_effect = requests.exceptions.ConnectionError("Connection refused")
    
        api = ServiceNowAPI(self.instance_url, api_key=self.api_key, user_role=self.user_role)
        result = api._make_request("GET", "/api/now/table/incident", permission_needed="read_incidents")
    
        mock_has_permission.assert_called_once_with(self.user_role, "read_incidents")
        mock_request.assert_called_once_with("GET", f"{self.instance_url}/api/now/table/incident", timeout=10)
        self.assertIsNone(result)

    @patch('src.servicenow_api.ServiceNowAPI._make_request')
    def test_get_pending_requests(self, mock_make_request):
        mock_response = MagicMock()
        mock_response.json.return_value = {"result": [{"number": "REQ001"}]}
        mock_make_request.return_value = mock_response

        api = ServiceNowAPI(self.instance_url, api_key=self.api_key, user_role=self.user_role)
        requests = api.get_pending_requests()

        mock_make_request.assert_called_once_with(
            "GET",
            f"{self.instance_url}/api/now/table/sc_req_item",
            permission_needed="get_pending_requests",
            params={
                "sysparm_query": "active=true^stateIN1,2",
                "sysparm_fields": "number,short_description,assigned_to,state"
            }
        )
        self.assertEqual(requests, {"result": [{"number": "REQ001"}]})

    @patch('src.servicenow_api.ServiceNowAPI._make_request')
    def test_update_ticket_status(self, mock_make_request):
        mock_make_request.return_value = {"result": {"number": "INC001", "state": "3"}}
    
        api = ServiceNowAPI(self.instance_url, api_key=self.api_key, user_role=self.user_role)
        
        payload = {"state": "3", "comments": "Work complete"}
        updated_ticket = api.update_ticket_status("INC001", "3", "Work complete")
    
        mock_make_request.assert_called_once_with(
            "PUT",
            f"{api.instance_url}/api/now/table/incident/INC001",
            permission_needed="update_servicenow_tickets",
            json=payload
        )
        self.assertEqual(updated_ticket, {"result": {"number": "INC001", "state": "3"}})

if __name__ == '__main__':
    unittest.main()