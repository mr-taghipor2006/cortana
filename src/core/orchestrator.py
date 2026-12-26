
from src.core.request import CortanaRequest
from src.core.request_tracker import CortanaRequestTracker


class CortanaOrchestrator:
    """
    CortanaOrchestrator : .هماهنگ‌کننده جریان پردازش درخواست‌ها
    """

    def __init__(self, brain, tracker):
        self.brain = brain
        self.tracker = tracker

    def handle_request(self, request: CortanaRequest):

        self.tracker.register_request(request.request_id)

        # بررسی وضعیت Brain
        if not self.brain.is_active:
            self.tracker.update_status(
                request.request_id,
                "rejected"
            )

            return "Cortana is currently inactive."

        self.tracker.update_status(
            request.request_id,
            "processing"
        )

        try:
            response = self.brain.think(request.message)

        except Exception:
            self.tracker.update_status(
                request.request_id,
                "failed"
            )
            raise

        self.tracker.update_status(
            request.request_id,
            "completed"
        )

        return response
