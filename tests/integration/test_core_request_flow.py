import unittest

from src.core.brain import CortanaBrain
from src.core.request import CortanaRequest
from src.core.request_tracker import CortanaRequestTracker
from src.core.orchestrator import CortanaOrchestrator
from unittest.mock import patch


class TestCortanaCoreRequestFlow(unittest.TestCase):

    def setUp(self):

        self.brain = CortanaBrain()
        self.tracker = CortanaRequestTracker()

        self.orchestrator = CortanaOrchestrator(
            self.brain,
            self.tracker
        )
         
    def test_core_request_flow_completes_successfully(self):

        request = CortanaRequest(
            message="Hello Cortana!"
        )

        response = self.orchestrator.handle_request(request)

        self.assertEqual(
            response,
            "You said: Hello Cortana!"
        )

        self.assertEqual(
            self.tracker.get_status(request.request_id),
            "completed"
        )

        self.assertEqual(
            self.brain.get_memory(),
            ["Hello Cortana!"]
        )
         
    def test_core_request_flow_is_rejected_when_brain_is_inactive(self):

        self.brain.deactivate()

        request = CortanaRequest(
            message="Hello Cortana!"
        )

        response = self.orchestrator.handle_request(request)

        self.assertEqual(
            response,
            "Cortana is currently inactive."
        )

        self.assertEqual(
            self.tracker.get_status(request.request_id),
            "rejected"
        )

        self.assertEqual(
            self.brain.get_memory(),
            []
        )
         
    def test_core_request_flow_is_failed_when_brain_raises_error(self):

        request = CortanaRequest(
            message="Hello Cortana!"
        )

        with patch.object(
            self.brain,
            "think",
            side_effect=RuntimeError("Brain processing failed.")
        ):

            with self.assertRaisesRegex(
                RuntimeError,
                "Brain processing failed."
            ):
                self.orchestrator.handle_request(request)

        self.assertEqual(
            self.tracker.get_status(request.request_id),
            "failed"
        )

        self.assertEqual(
            self.brain.get_memory(),
            []
        )