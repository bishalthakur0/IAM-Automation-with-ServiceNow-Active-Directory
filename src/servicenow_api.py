import requests
import time
from .role_management import RoleManager

class ServiceNowAPI:
    def __init__(self, instance_url, username=None, password=None, api_key=None, max_retries=3, retry_delay=5, user_role="admin"):
        self.instance_url = instance_url
        self.max_retries = max_retries
        self.retry_delay = retry_delay
        self.session = requests.Session()
        self.role_manager = RoleManager()
        self.user_role = user_role

        if api_key:
            self.session.headers.update({"Authorization": f"Bearer {api_key}", 'Content-Type': 'application/json', 'Accept': 'application/json'})
            # For ServiceNow, API key might be passed as a custom header or part of basic auth username
            # This is a placeholder for more robust API key handling.
        elif username and password:
            self.session.auth = (username, password)
            self.session.headers.update({'Content-Type': 'application/json', 'Accept': 'application/json'})
            # Note: Basic authentication is used here. For production, consider more secure methods like OAuth 2.0.
        else:
            raise ValueError("Either username/password or api_key must be provided for authentication.")

    def _make_request(self, method, url, permission_needed, **kwargs):
        if not self.role_manager.has_permission(self.user_role, permission_needed):
            print(f"Permission denied: Your role ({self.user_role}) does not have permission to {permission_needed}.")
            return None

        for attempt in range(self.max_retries):
            full_url = f"{self.instance_url}{url}"
            try:
                response = self.session.request(method, full_url, timeout=10, **kwargs)
                response.raise_for_status()  # Raise HTTPError for bad responses (4xx or 5xx)
                return response
            except requests.exceptions.HTTPError as e:
                print(f"HTTP Error: {e}")
                return None  # Do not retry on HTTP errors
            except requests.exceptions.ConnectionError as e:
                print(f"Connection Error: {e}")
                return None  # Do not retry on connection errors
            except requests.exceptions.RequestException as e:
                print(f"Request failed (attempt {attempt + 1}/{self.max_retries}): {e}")
                if attempt < self.max_retries - 1:
                    time.sleep(self.retry_delay)
                else:
                    return None  # Return None if all retries fail

    def get_pending_requests(self):
        if not self.role_manager.has_permission(self.user_role, "get_pending_requests"):
            print(f"Permission denied: Your role ({self.user_role}) does not have permission to read ServiceNow requests.")
            return []

        endpoint = "/api/now/table/sc_req_item"
        params = {
            "sysparm_query": "active=true^stateIN1,2",
            "sysparm_fields": "number,short_description,assigned_to,state"
        }
        response = self._make_request("GET", f"{self.instance_url}{endpoint}", permission_needed="get_pending_requests", params=params)
        
        if response and response.status_code == 200:
            return response.json()
        return None

    def update_ticket_status(self, request_id, status, comments):
        print(f"Updating ticket {request_id} status to {status} with comments: {comments}")
        url = f"{self.instance_url}/api/now/table/incident/{request_id}"
        payload = {"state": status, "comments": comments}
        response = self._make_request("PUT", url, permission_needed="update_servicenow_tickets", json=payload)
        if response:
            return response
        return {"status": "failed", "request_id": request_id, "new_status": status}
        return {"status": "success", "request_id": request_id, "new_status": status}