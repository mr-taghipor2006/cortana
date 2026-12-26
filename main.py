
from src.core.brain import CortanaBrain
from src.core.request import CortanaRequest
from src.core.request_tracker import CortanaRequestTracker
from src.core.orchestrator import CortanaOrchestrator


brain = CortanaBrain()
tracker = CortanaRequestTracker()

orchestrator = CortanaOrchestrator(brain, tracker)


# Request 1: Successful processing
request1 = CortanaRequest("Hello Cortana!")

response1 = orchestrator.handle_request(request1)

print("Response 1:", response1)
print("Status 1:", tracker.get_status(request1.request_id))


# Request 2: Brain inactive
brain.deactivate()

request2 = CortanaRequest("How are you?")

response2 = orchestrator.handle_request(request2)

print("\nResponse 2:", response2)
print("Status 2:", tracker.get_status(request2.request_id))


# Request 3: Brain activated again
brain.activate()

request3 = CortanaRequest("I am back!")

response3 = orchestrator.handle_request(request3)

print("\nResponse 3:", response3)
print("Status 3:", tracker.get_status(request3.request_id))


# Final results
print("\nFinal Memory:", brain.get_memory())
print("All Requests:", tracker.requests)


# Test: Processing failure

class FaultyBrain:
    is_active = True

    def think(self, message):
        raise RuntimeError("Simulated processing error.")


faulty_brain = FaultyBrain()
faulty_tracker = CortanaRequestTracker()

faulty_orchestrator = CortanaOrchestrator(
    faulty_brain,
    faulty_tracker
)

error_request = CortanaRequest("Test error handling")

try:
    faulty_orchestrator.handle_request(error_request)

except RuntimeError as error:
    print("\nProcessing Error:", error)

print("Error Request Status:",
      faulty_tracker.get_status(error_request.request_id))