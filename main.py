
from src.core.brain import CortanaBrain
from src.core.request_tracker import CortanaRequestTracker
from src.core.orchestrator import CortanaOrchestrator


def create_cortana():
    """
    ساخت و آماده‌سازی اجزای اصلی Cortana
    """

    brain = CortanaBrain()
    tracker = CortanaRequestTracker()

    orchestrator = CortanaOrchestrator(
        brain,
        tracker
    )

    return brain, tracker, orchestrator


def main():
    """
    نقطه ورود اصلی برنامه
    """

    brain, tracker, orchestrator = create_cortana()

    print(brain.get_identity())
    print("Cortana is ready.")


if __name__ == "__main__":
    main()
