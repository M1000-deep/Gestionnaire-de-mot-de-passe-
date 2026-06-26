import os
import tempfile
import unittest
from unittest.mock import patch
import password_manager
from utils.file_manager import decrypt_file
from utils.hash_manager import generate_hash, store_key


class MenuTests(unittest.TestCase):
    def test_menu_1_reprompts_on_invalid_input(self):
        with patch('builtins.input', side_effect=['abc', '1']):
            choice = password_manager.menu_1()
        self.assertEqual(choice, 1)

    def test_menu_2_reprompts_on_invalid_input(self):
        with patch('builtins.input', side_effect=['xyz', '4']):
            choice = password_manager.menu_2()
        self.assertEqual(choice, 4)


class FileManagerTests(unittest.TestCase):
    def test_decrypt_file_returns_false_for_plain_text_file(self):
        with tempfile.TemporaryDirectory() as tempdir:
            previous_cwd = os.getcwd()
            os.chdir(tempdir)
            try:
                username = 'alice'
                password = 'secret'
                store_key(username, generate_hash(username, password))
                with open(f'{username}.credentials', 'w', encoding='utf-8') as credentials_file:
                    credentials_file.write('service\tuser\tplain-password\n')
                self.assertFalse(decrypt_file(username, password))
            finally:
                os.chdir(previous_cwd)


if __name__ == '__main__':
    unittest.main()
