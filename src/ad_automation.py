import pyad.adobject
import pyad.aduser
import pyad.adgroup
import time
from .role_management import RoleManager

class ADAutomation:
    def __init__(self, max_retries=3, retry_delay=5, user_role="admin"):
        self.max_retries = max_retries
        self.retry_delay = retry_delay
        self.role_manager = RoleManager()
        self.user_role = user_role

    def _execute_ad_operation(self, operation_func, permission_needed, *args, **kwargs):
        if not self.role_manager.has_permission(self.user_role, permission_needed):
            print(f"Permission denied: Your role ({self.user_role}) does not have permission to {permission_needed}.")
            return False

        for attempt in range(self.max_retries):
            try:
                return operation_func(*args, **kwargs)
            except Exception as e:
                print(f"AD operation failed (attempt {attempt + 1}/{self.max_retries}): {e}")
                if attempt < self.max_retries - 1:
                    time.sleep(self.retry_delay)
                else:
                    raise  # Re-raise the last exception if all retries fail

    def create_user(self, username, password, ou_path):
        print(f"Attempting to create user: {username} in {ou_path}")
        return self._execute_ad_operation(self._create_user_internal, "create_ad_user", username, password, ou_path)

    def _create_user_internal(self, username, password, ou_path):
        try:
            # Dummy implementation
            # pyad.aduser.ADUser.create(username, password, ou_path)
            print(f"User {username} created successfully (dummy).")
            return True
        except Exception as e:
            print(f"Error creating user {username}: {e}")
            return False

    def modify_user(self, username, new_attributes):
        print(f"Attempting to modify user: {username} with {new_attributes}")
        return self._execute_ad_operation(self._modify_user_internal, "modify_user", username, new_attributes)

    def _modify_user_internal(self, username, new_attributes):
        try:
            # Dummy implementation
            # user = pyad.aduser.ADUser.from_cn(username)
            # for attr, value in new_attributes.items():
            #     setattr(user, attr, value)
            # user.update()
            print(f"User {username} modified successfully (dummy).")
            return True
        except Exception as e:
            print(f"Error modifying user {username}: {e}")
            return False

    def delete_user(self, username):
        print(f"Attempting to delete user: {username}")
        return self._execute_ad_operation(self._delete_user_internal, "delete_ad_user", username)

    def _delete_user_internal(self, username):
        try:
            user = pyad.aduser.ADUser.from_cn(username)
            user.delete()
            print(f"User {username} deleted successfully.")
            return True
        except Exception as e:
            print(f"Error deleting user {username}: {e}")
            return False

    def add_user_to_group(self, username, group_name):
        print(f"Attempting to add user {username} to group {group_name}")
        return self._execute_ad_operation(self._add_user_to_group_internal, "add_user_to_group", username, group_name)

    def _add_user_to_group_internal(self, username, group_name):
        try:
            # Dummy implementation
            # user = pyad.aduser.ADUser.from_cn(username)
            # group = pyad.adgroup.ADGroup.from_cn(group_name)
            # group.add_members(user)
            print(f"User {username} added to group {group_name} successfully (dummy).")
            return True
        except Exception as e:
            print(f"Error adding user {username} to group {group_name}: {e}")
            return False

    def remove_user_from_group(self, username, group_name):
        print(f"Attempting to remove user {username} from group {group_name}")
        return self._execute_ad_operation(self._remove_user_from_group_internal, "manage_ad_group_membership", username, group_name)

    def _remove_user_from_group_internal(self, username, group_name):
        try:
            user = pyad.aduser.ADUser.from_cn(username)
            group = pyad.adgroup.ADGroup.from_cn(group_name)
            group.remove_members(user)
            print(f"User {username} removed from group {group_name} successfully.")
            return True
        except Exception as e:
            print(f"Error removing user {username} from group {group_name}: {e}")
            return False

    def reset_password(self, username, new_password):
        print(f"Attempting to reset password for user: {username}")
        return self._execute_ad_operation(self._reset_password_internal, "reset_ad_password", username, new_password)

    def _reset_password_internal(self, username, new_password):
        try:
            user = pyad.aduser.ADUser.from_cn(username)
            user.set_password(new_password)
            print(f"Password for user {username} reset successfully.")
            return True
        except Exception as e:
            print(f"Error resetting password for user {username}: {e}")
            return False

    def unlock_account(self, username):
        print(f"Attempting to unlock account: {username}")
        return self._execute_ad_operation(self._unlock_account_internal, "unlock_ad_account", username)

    def _unlock_account_internal(self, username):
        try:
            user = pyad.aduser.ADUser.from_cn(username)
            user.unlock()
            print(f"Account for user {username} unlocked successfully.")
            return True
        except Exception as e:
            print(f"Error unlocking account for user {username}: {e}")
            return False

    def manage_folder_permissions(self, folder_path, username, permission_type, action):
        print(f"Attempting to {action} {permission_type} permissions for {username} on {folder_path}")
        return self._execute_ad_operation(self._manage_folder_permissions_internal, "manage_folder_permissions", folder_path, username, permission_type, action)

    def _manage_folder_permissions_internal(self, folder_path, username, permission_type, action):
        try:
            # Dummy implementation using pywinrm or similar for remote PowerShell
            # Example PowerShell command (requires WinRM configured on target server):
            # if action == "add":
            #     command = f"icacls \"{folder_path}\" /grant \"{username}:({permission_type})\""
            # elif action == "remove":
            #     command = f"icacls \"{folder_path}\" /remove \"{username}\""
            # else:
            #     print("Invalid action. Use 'add' or 'remove'.")
            #     return False
            #
            # # Execute command via pywinrm
            # # from winrm import Protocol
            # # p = Protocol(endpoint='http://<winrm_host>:5985/wsman', username='<winrm_user>', password='<winrm_pass>')
            # # shell_id = p.open_shell()
            # # command_id = p.run_command(shell_id, command)
            # # stdout, stderr, status_code = p.get_command_output(shell_id, command_id)
            # # p.cleanup_command(shell_id, command_id)
            # # p.close_shell(shell_id)
            #
            # print(f"Executed dummy command: {command}")
            print(f"Permissions for {username} on {folder_path} {action}ed successfully (dummy).")
            return True
        except Exception as e:
            print(f"Error managing folder permissions: {e}")
            return False