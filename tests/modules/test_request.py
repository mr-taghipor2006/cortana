import unittest
from dataclasses import FrozenInstanceError

from src.core.request import CortanaRequest


class TestCortanaRequest(unittest.TestCase):

    def test_valid_request(self):
        request = CortanaRequest("Hello Cortana!")

        self.assertEqual(request.message, "Hello Cortana!")
        self.assertEqual(request.source, "user")

    def test_custom_source(self):
        request = CortanaRequest(
            "Hello Cortana!",
            source="voice"
        )

        self.assertEqual(request.source, "voice")

    def test_empty_message(self):
        with self.assertRaises(ValueError):
            CortanaRequest("")

        with self.assertRaises(ValueError):
            CortanaRequest("   ")

    def test_invalid_message_type(self):
        with self.assertRaises(TypeError):
            CortanaRequest(123)

    def test_invalid_source(self):
        with self.assertRaises(ValueError):
            CortanaRequest("Hello", source="")

        with self.assertRaises(TypeError):
            CortanaRequest("Hello", source=123)

    def test_unique_request_ids(self):
        request_1 = CortanaRequest("Message 1")
        request_2 = CortanaRequest("Message 2")

        self.assertNotEqual(
            request_1.request_id,
            request_2.request_id
        )

    def test_request_is_immutable(self):
        request = CortanaRequest("Hello")

        with self.assertRaises(FrozenInstanceError):
            request.message = "Changed"


if __name__ == "__main__":
    unittest.main()