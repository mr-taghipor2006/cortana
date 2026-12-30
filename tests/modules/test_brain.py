
import unittest

from src.core.brain import CortanaBrain


class TestCortanaBrain(unittest.TestCase):

    def setUp(self):
        """ساخت یک Brain مستقل برای هر آزمایش"""
        self.brain = CortanaBrain()

    def test_brain_initial_state(self):
        self.assertTrue(self.brain.is_active)
        self.assertEqual(self.brain.get_memory(), [])

    def test_brain_activation_and_deactivation(self):
        self.brain.deactivate()
        self.assertFalse(self.brain.is_active)

        self.brain.activate()
        self.assertTrue(self.brain.is_active)

    def test_brain_stores_message(self):
        response = self.brain.think("Hello Cortana!")

        self.assertEqual(response, "You said: Hello Cortana!")
        self.assertIn("Hello Cortana!", self.brain.get_memory())

    def test_inactive_brain_does_not_store_message(self):
        self.brain.deactivate()

        response = self.brain.think("Hello Cortana!")

        self.assertEqual(
            response,
            "Cortana is currently inactive."
        )
        self.assertEqual(self.brain.get_memory(), [])

    def test_brain_memory_limit(self):
        brain = CortanaBrain(memory_limit=2)

        brain.think("Message 1")
        brain.think("Message 2")
        brain.think("Message 3")

        self.assertEqual(
            brain.get_memory(),
            ["Message 2", "Message 3"]
        )


if __name__ == "__main__":
    unittest.main()
