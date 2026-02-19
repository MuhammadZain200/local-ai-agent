import logging
from llm.llm_client import LocalLLM
from tools.calculator import calculate


class AutonomousAgent:

    def __init__(self, goal):
        self.goal = goal
        self.llm = LocalLLM()

    def think(self):
        return self.llm.chat(
            f"Goal: {self.goal}\nDecide the next action. "
            f"If math is required, respond starting with 'calc:'."
        )

    def act(self, plan):
        try:
            if plan.lower().startswith("calc:"):
                expression = plan[5:].strip()
                return calculate(expression)
            return f"Simulated action: {plan}"
        except Exception as e:
            logging.error(f"Tool execution failed: {e}")
            return f"Error: {e}"

    def reflect(self, plan, observation):
        try:
            return self.llm.chat(
                f"Action: {plan}\nObservation: {observation}\nReflect on the result."
            )
        except Exception as e:
            logging.error(f"Reflection failed: {e}")
            return "Reflection error."

    def run(self):
        while True:
            try:
                plan = self.think()
                logging.info(f"Plan: {plan}")

                observation = self.act(plan)
                logging.info(f"Observation: {observation}")

                reflection = self.reflect(plan, observation)
                logging.info(f"Reflection: {reflection}")

                stop = self.llm.chat(
                    f"Is the goal '{self.goal}' complete? Answer yes or no."
                )

                if stop.lower().strip() == "yes":
                    logging.info("Goal completed.")
                    break

            except Exception as e:
                logging.error(f"Agent crashed: {e}")
                break
