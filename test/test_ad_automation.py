import unittest
from unittest.mock import patch, MagicMock
from src.ad_automation import ADAutomation
from src.role_management import RoleManager

class TestADAutomation(unittest.TestCase):
    def setUp(self):
        self.user_role = "admin"
        self.role_manager = RoleManager()
        self.ad_automation = ADAutomation(user_role=self.user_role)

    @patch('src.role_management.RoleManager.has_permission')
    @patch('pyad.aduser.ADUser.create')
    def test_create_user_success(self, mock_aduser_create, mock_has_permission):
        mock_has_permission.return_value = True
        mock_aduser_create.return_value = MagicMock()
        
        result = self.ad_automation.create_user("testuser", "password", "OU=Users,DC=example,DC=com")
        
        mock_has_permission.assert_called_once_with(self.user_role, "create_ad_user")
        mock_aduser_create.assert_called_once_with("testuser", "password", "OU=Users,DC=example,DC=com")
        self.assertTrue(result)

    @patch('src.role_management.RoleManager.has_permission')
    def test_create_user_permission_denied(self, mock_has_permission):
        mock_has_permission.return_value = False
        
        result = self.ad_automation.create_user("testuser", "password", "OU=Users,DC=example,DC=com")
        
        mock_has_permission.assert_called_once_with(self.user_role, "create_ad_user")
        self.assertFalse(result)

    @patch('src.role_management.RoleManager.has_permission')
    @patch('pyad.aduser.ADUser.from_cn')
    @patch('pyad.aduser.ADUser.set_password')
    def test_reset_password_success(self, mock_set_password, mock_aduser_from_cn, mock_has_permission):
        mock_has_permission.return_value = True
        mock_user = MagicMock()
        mock_aduser_from_cn.return_value = mock_user
        
        result = self.ad_automation.reset_password("testuser", "new_password")
        
        mock_has_permission.assert_called_once_with(self.user_role, "reset_ad_password")
        mock_aduser_from_cn.assert_called_once_with("testuser")
        mock_user.set_password.assert_called_once_with("new_password")
        self.assertTrue(result)

    @patch('src.role_management.RoleManager.has_permission')
    def test_reset_password_permission_denied(self, mock_has_permission):
        mock_has_permission.return_value = False
        
        result = self.ad_automation.reset_password("testuser", "new_password")
        
        mock_has_permission.assert_called_once_with(self.user_role, "reset_ad_password")
        self.assertFalse(result)

    @patch('src.role_management.RoleManager.has_permission')
    @patch('pyad.aduser.ADUser.from_cn')
    @patch('pyad.aduser.ADUser.unlock')
    def test_unlock_account_success(self, mock_unlock, mock_aduser_from_cn, mock_has_permission):
        mock_has_permission.return_value = True
        mock_user = MagicMock()
        mock_aduser_from_cn.return_value = mock_user
        
        result = self.ad_automation.unlock_account("testuser")
        
        mock_has_permission.assert_called_once_with(self.user_role, "unlock_ad_account")
        mock_aduser_from_cn.assert_called_once_with("testuser")
        mock_user.unlock.assert_called_once()
        self.assertTrue(result)

    @patch('src.role_management.RoleManager.has_permission')
    def test_unlock_account_permission_denied(self, mock_has_permission):
        mock_has_permission.return_value = False
        
        result = self.ad_automation.unlock_account("testuser")
        
        mock_has_permission.assert_called_once_with(self.user_role, "unlock_ad_account")
        self.assertFalse(result)

    @patch('src.role_management.RoleManager.has_permission')
    @patch('pyad.adgroup.ADGroup.from_cn')
    @patch('pyad.aduser.ADUser.from_cn')
    @patch('pyad.adgroup.ADGroup.add_members')
    def test_add_user_to_group_success(self, mock_add_members, mock_aduser_from_cn, mock_adgroup_from_cn, mock_has_permission):
        mock_has_permission.return_value = True
        mock_group = MagicMock()
        mock_user = MagicMock()
        mock_adgroup_from_cn.return_value = mock_group
        mock_aduser_from_cn.return_value = mock_user
        
        result = self.ad_automation.add_user_to_group("testuser", "testgroup")
        
        mock_has_permission.assert_called_once_with(self.user_role, "manage_ad_group_membership")
        mock_adgroup_from_cn.assert_called_once_with("testgroup")
        mock_aduser_from_cn.assert_called_once_with("testuser")
        mock_group.add_members.assert_called_once_with([mock_user])
        self.assertTrue(result)

    @patch('src.role_management.RoleManager.has_permission')
    def test_add_user_to_group_permission_denied(self, mock_has_permission):
        mock_has_permission.return_value = False
        
        result = self.ad_automation.add_user_to_group("testuser", "testgroup")
        
        mock_has_permission.assert_called_once_with(self.user_role, "manage_ad_group_membership")
        self.assertFalse(result)

    @patch('src.role_management.RoleManager.has_permission')
    @patch('pyad.adgroup.ADGroup.from_cn')
    @patch('pyad.aduser.ADUser.from_cn')
    @patch('pyad.adgroup.ADGroup.remove_members')
    def test_remove_user_from_group_success(self, mock_remove_members, mock_aduser_from_cn, mock_adgroup_from_cn, mock_has_permission):
        mock_has_permission.return_value = True
        mock_group = MagicMock()
        mock_user = MagicMock()
        mock_adgroup_from_cn.return_value = mock_group
        mock_aduser_from_cn.return_value = mock_user
        
        result = self.ad_automation.remove_user_from_group("testuser", "testgroup")
        
        mock_has_permission.assert_called_once_with(self.user_role, "manage_ad_group_membership")
        mock_adgroup_from_cn.assert_called_once_with("testgroup")
        mock_aduser_from_cn.assert_called_once_with("testuser")
        mock_group.remove_members.assert_called_once_with(mock_user)
        self.assertTrue(result)

    @patch('src.role_management.RoleManager.has_permission')
    def test_remove_user_from_group_permission_denied(self, mock_has_permission):
        mock_has_permission.return_value = False
        
        result = self.ad_automation.remove_user_from_group("testuser", "testgroup")
        
        mock_has_permission.assert_called_once_with(self.user_role, "manage_ad_group_membership")
        self.assertFalse(result)

    @patch('src.role_management.RoleManager.has_permission')
    @patch('pyad.aduser.ADUser.from_cn')
    @patch('pyad.aduser.ADUser.delete')
    def test_delete_user_success(self, mock_delete, mock_aduser_from_cn, mock_has_permission):
        mock_has_permission.return_value = True
        mock_user = MagicMock()
        mock_aduser_from_cn.return_value = mock_user
        
        result = self.ad_automation.delete_user("testuser")
        
        mock_has_permission.assert_called_once_with(self.user_role, "delete_ad_user")
        mock_aduser_from_cn.assert_called_once_with("testuser")
        mock_user.delete.assert_called_once()
        self.assertTrue(result)

    @patch('src.role_management.RoleManager.has_permission')
    def test_delete_user_permission_denied(self, mock_has_permission):
        mock_has_permission.return_value = False
        
        result = self.ad_automation.delete_user("testuser")
        
        mock_has_permission.assert_called_once_with(self.user_role, "delete_ad_user")
        self.assertFalse(result)

if __name__ == '__main__':
    unittest.main()