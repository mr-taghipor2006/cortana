class CortanaRequestTracker:
    """
    CortanaRequestTracker : .مدیریت وضعیت درخواست‌ها و کنترل ترتیب تغییر وضعیت‌ها
    """

    def __init__(self):
        self.requests = {}

    def register_request(self, request_id):

        if request_id in self.requests:
            raise ValueError("Request ID already exists.")

        self.requests[request_id] = "received"

    
    def update_status(self, request_id, status):

        if request_id not in self.requests:
            raise KeyError("Request ID not found.")

        current_status = self.requests[request_id]

        allowed_transitions = {
            "received": {"processing", "rejected"},
            "processing": {"completed", "failed"}
        }

        if status not in allowed_transitions.get(current_status, set()):
            raise ValueError(
                f"Invalid status transition: {current_status} -> {status}"
            )

        self.requests[request_id] = status



    def get_status(self, request_id):
        return self.requests.get(request_id)