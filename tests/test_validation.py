
import unittest
from unittest.mock import patch

from app import app


class ValidationTests(unittest.TestCase):

    def setUp(self):
        # Create a test client without starting the server
        self.client = app.test_client()

        self.valid_data = {
            "name": "Test Customer",
            "email": "test.customer@example.com",
            "request_type": "New project",
            "message": "I need help with a new project."
        }

    def test_empty_name_is_rejected(self):
        data = self.valid_data.copy()
        data["name"] = ""

        with patch("app.add_request") as mock_add:
            response = self.client.post("/", data=data)

            self.assertEqual(response.status_code, 200)
            mock_add.assert_not_called()

    def test_name_over_100_characters_is_rejected(self):
        data = self.valid_data.copy()
        data["name"] = "A" * 101

        with patch("app.add_request") as mock_add:
            response = self.client.post("/", data=data)

            self.assertEqual(response.status_code, 200)
            mock_add.assert_not_called()
    def test_invalid_email_is_rejected(self):
        invalid_emails = [
            "",
            "invalid-email",
            "a..b@example.com",
            "a@-example.com",
            "a@example..com"
        ]

        for email in invalid_emails:
            with self.subTest(email=email):
                data = self.valid_data.copy()
                data["email"] = email

                with patch("app.add_request") as mock_add:
                    response = self.client.post("/", data=data)

                    self.assertEqual(response.status_code, 200)
                    self.assertIn(b'id="email-error"', response.data)
                    mock_add.assert_not_called()

    def test_invalid_request_type_is_rejected(self):
        data = self.valid_data.copy()
        data["request_type"] = "Invalid Type"

        with patch("app.add_request") as mock_add:
            response = self.client.post("/", data=data)

            self.assertEqual(response.status_code, 200)
            mock_add.assert_not_called()

    def test_empty_message_is_rejected(self):
        data = self.valid_data.copy()
        data["message"] = ""

        with patch("app.add_request") as mock_add:
            response = self.client.post("/", data=data)

            self.assertEqual(response.status_code, 200)
            mock_add.assert_not_called()

    def test_message_over_2000_characters_is_rejected(self):
        data = self.valid_data.copy()
        data["message"] = "A" * 2001

        with patch("app.add_request") as mock_add:
            response = self.client.post("/", data=data)

            self.assertEqual(response.status_code, 200)
            mock_add.assert_not_called()

    def test_valid_request_is_accepted(self):
        with patch("app.add_request") as mock_add:
            response = self.client.post("/", data=self.valid_data)

            self.assertEqual(response.status_code, 302)
            mock_add.assert_called_once_with(
                "Test Customer",
                "test.customer@example.com",
                "New project",
                "I need help with a new project."
            )


if __name__ == "__main__":
    unittest.main()
