import threading
import queue
import time
import random

# Shared message bus for agent communication
message_bus = queue.Queue()

# Base class for all agents
class Agent(threading.Thread):
    def __init__(self, name):
        super().__init__(daemon=True)
        self.name = name

    def send(self, recipient, content):
        """Send a message to another agent."""
        message_bus.put({"sender": self.name, "recipient": recipient, "content": content})

    def receive(self, msg):
        """Handle incoming message."""
        raise NotImplementedError

    def run(self):
        """Listen for messages."""
        while True:
            msg = message_bus.get()
            if msg["recipient"] == self.name:
                self.receive(msg)

# Agent that generates random numbers
class NumberAgent(Agent):
    def __init__(self, name, target):
        super().__init__(name)
        self.target = target

    def run(self):
        while True:
            num = random.randint(1, 10)
            print(f"🎲 {self.name} generated number: {num}")
            self.send(self.target, num)
            time.sleep(2)

# Agent that adds received numbers
class SumAgent(Agent):
    def __init__(self, name):
        super().__init__(name)
        self.total = 0

    def receive(self, msg):
        value = msg["content"]
        print(f"➕ {self.name} received {value} from {msg['sender']}")
        self.total += value
        print(f"   Current total = {self.total}")

# Agent that monitors system status
class MonitorAgent(Agent):
    def __init__(self, name):
        super().__init__(name)

    def run(self):
        while True:
            print("👁️  System running smoothly...")
            time.sleep(5)

# Main setup
if __name__ == "__main__":
    sum_agent = SumAgent("SumAgent")
    num_agent1 = NumberAgent("NumberAgent1", "SumAgent")
    num_agent2 = NumberAgent("NumberAgent2", "SumAgent")
    monitor_agent = MonitorAgent("Monitor")

    # Start all agents
    sum_agent.start()
    num_agent1.start()
    num_agent2.start()
    monitor_agent.start()

    # Keep main thread alive
    while True:
        time.sleep(1)
