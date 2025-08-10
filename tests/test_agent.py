import unittest
from agentic_ai.agent import Agent

class TestAgent(unittest.TestCase):
    def test_act(self):
        agent = Agent("TestAgent")
        result = agent.act("Hello")
        self.assertEqual(result, "TestAgent received: Hello")

if __name__ == "__main__":
    unittest.main()
