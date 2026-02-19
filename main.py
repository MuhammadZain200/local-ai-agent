import logging
from agent import AutonomousAgent

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    handlers=[
        logging.FileHandler("agent.log"),
        logging.StreamHandler()
    ]
)

if __name__ == "__main__":
    agent = AutonomousAgent(goal="Solve 2 + 3 using the calculator")
    agent.run()
