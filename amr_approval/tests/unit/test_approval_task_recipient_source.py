import importlib.util
from pathlib import Path
import unittest
from unittest.mock import Mock


MODULE_PATH = Path(__file__).resolve().parents[2] / 'tools' / 'approval_recipients.py'
SPEC = importlib.util.spec_from_file_location('approval_recipients', MODULE_PATH)
RECIPIENTS = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(RECIPIENTS)


class TestApprovalTaskRecipientSource(unittest.TestCase):
    def test_template_is_the_runtime_recipient_source(self):
        expected_users = object()
        template = Mock(get_users=Mock(return_value=expected_users))
        task = Mock()
        prepare_dict = {'approval_task_line': object()}
        result = RECIPIENTS.get_runtime_recipients(task, template, prepare_dict)
        self.assertIs(result, expected_users)
        template.get_users.assert_called_once_with(**prepare_dict)
        task.get_users.assert_not_called()

    def test_missing_template_returns_empty_users_without_legacy_fallback(self):
        empty_users = object()
        task = Mock()
        task.env = {'res.users': Mock(browse=Mock(return_value=empty_users))}
        result = RECIPIENTS.get_runtime_recipients(task, None, {})
        self.assertIs(result, empty_users)
        task.get_users.assert_not_called()


if __name__ == '__main__':
    unittest.main()
