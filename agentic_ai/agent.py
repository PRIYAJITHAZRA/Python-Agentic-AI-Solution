class Agent:
    def __init__(self, name):
        self.name = name

    def act(self, observation):
        # Implement agent logic here
        return f"{self.name} received: {observation}"
