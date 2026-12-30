import unittest

from src.core.request_tracker import CortanaRequestTracker


class TestCortanaRequestTracker(unittest.TestCase):

    def setUp(self):
        self.tracker = CortanaRequestTracker()

    def test_register_request(self):
        self.tracker.register_request("request-1")

        self.assertEqual(
            self.tracker.get_status("request-1"),
            "received"
        )

    def test_duplicate_request(self):
        self.tracker.register_request("request-1")

        with self.assertRaises(ValueError):
            self.tracker.register_request("request-1")

    def test_valid_status_transitions(self):
        self.tracker.register_request("request-1")

        self.tracker.update_status("request-1", "processing")
        self.assertEqual(
            self.tracker.get_status("request-1"),
            "processing"
        )

        self.tracker.update_status("request-1", "completed")
        self.assertEqual(
            self.tracker.get_status("request-1"),
            "completed"
        )

    def test_rejected_transition(self):
        self.tracker.register_request("request-1")

        self.tracker.update_status("request-1", "rejected")

        self.assertEqual(
            self.tracker.get_status("request-1"),
            "rejected"
        )

        with self.assertRaises(ValueError):
            self.tracker.update_status("request-1", "processing")

    def test_failed_transition(self):
        self.tracker.register_request("request-1")
        self.tracker.update_status("request-1", "processing")
        self.tracker.update_status("request-1", "failed")

        self.assertEqual(
            self.tracker.get_status("request-1"),
            "failed"
        )

    def test_unknown_request(self):
        with self.assertRaises(KeyError):
            self.tracker.update_status("unknown-id", "processing")

        self.assertIsNone(
            self.tracker.get_status("unknown-id")
        )


if __name__ == "__main__":
    unittest.main()