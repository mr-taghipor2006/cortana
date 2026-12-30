import unittest

from src.core.brain import CortanaBrain
from src.core.request import CortanaRequest
from src.core.request_tracker import CortanaRequestTracker
from src.core.orchestrator import CortanaOrchestrator


class TestCortanaOrchestrator(unittest.TestCase):

    def setUp(self):
        self.brain = CortanaBrain()
        self.tracker = CortanaRequestTracker()

        self.orchestrator = CortanaOrchestrator(
            self.brain,
            self.tracker
        )

    def test_successful_request(self):
        request = CortanaRequest("Hello Cortana!")

        response = self.orchestrator.handle_request(request)

        self.assertEqual(response, "You said: Hello Cortana!")
        self.assertEqual(
            self.tracker.get_status(request.request_id),
            "completed"
        )

    def test_inactive_brain_rejects_request(self):
        self.brain.deactivate()

        request = CortanaRequest("Hello Cortana!")

        response = self.orchestrator.handle_request(request)

        self.assertEqual(
            response,
            "Cortana is currently inactive."
        )
        self.assertEqual(
            self.tracker.get_status(request.request_id),
            "rejected"
        )

    def test_processing_failure(self):

        class FaultyBrain:
            is_active = True

            def think(self, message):
                raise RuntimeError("Simulated processing error.")

        faulty_tracker = CortanaRequestTracker()

        faulty_orchestrator = CortanaOrchestrator(
            FaultyBrain(),
            faulty_tracker
        )

        request = CortanaRequest("Test error")

        with self.assertRaises(RuntimeError):
            faulty_orchestrator.handle_request(request)

        self.assertEqual(
            faulty_tracker.get_status(request.request_id),
            "failed"
        )

    def test_request_is_registered_before_processing(self):
        request = CortanaRequest("Test registration")

        self.orchestrator.handle_request(request)

        self.assertIsNotNone(
            self.tracker.get_status(request.request_id)
        )


if __name__ == "__main__":
    unittest.main()