import unittest
from log_analyzer.filters import ErrorIterator
from log_analyzer.parser import parse_line, validate_password

class TestLogAnalyzer(unittest.TestCase):

    def test_parse_valid_line(self):
        line = "2024-01-15 09:32:11 ERROR 192.168.1.1 - Disk quota exceeded"
        result = parse_line(line)
        self.assertEqual(result["level"], "ERROR")
        self.assertEqual(result["ip"], "192.168.1.1")
        self.assertEqual(result["message"], "Disk quota exceeded")

    def test_parse_invalid_line(self):
        line = "Blah Blah Invalid Log Line"
        result = parse_line(line)
        self.assertIsNone(result)

    def test_error_iterator(self):
        lines = [
            "2024-01-15 INFO  10.0.0.5 - Login",
            "2024-01-15 ERROR 192.168.1.1 - Crash",
            "2024-01-15 WARNING 10.0.0.9 - Warn",
        ]
        iterator = ErrorIterator(lines)
        result_lines = list(iterator)
        self.assertEqual(len(result_lines), 1)
        self.assertTrue("ERROR" in result_lines[0])

    def test_password_validator(self):
        self.assertTrue(validate_password("ValidPass1!"))
        self.assertFalse(validate_password("short"))

if __name__ == "__main__":
    unittest.main()