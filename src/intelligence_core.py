from conversation import GoldenDragon
from learning_engine import LearningEngine
from kill_critic_security_v2 import KillCritic

class IntelligenceCore:
    def __init__(self):
        self.brain = GoldenDragon()
        self.learning = LearningEngine()
        self.critic = KillCritic()

    def respond(self, message):
        message = message.strip()
        if not message:
            return "Please give me an instruction, Creator."
        lower = message.lower()
        if lower.startswith("learn:"):
            lesson = message[6:].strip()
            if lesson:
                self.learning.add_lesson(lesson)
                return "Lesson saved."
        elif lower.startswith("research:"):
            research = message[9:].strip()
            if research:
                self.learning.add_research(research)
                self.critic.record("research", research)
                return "Research saved."
        elif lower.startswith("improve:"):
            idea = message[8:].strip()
            if idea:
                proposal = {
                    "id": len(self.critic.proposals) + 1,
                    "feature": idea,
                    "reason": "Creator instruction through Intelligence Core",
                    "status": "awaiting review",
                    "created": self.critic.timestamp(),
                    "approval": False
                }
                self.critic.proposals.append(proposal)
                self.critic.save()
                return "Programming proposal saved. Creator review is required. No code was changed."
            return "Please describe the improvement."
        elif lower == "status":
            return "Golden Dragon Intelligence Core is running. Learning and memory are connected."
        elif lower == "exit":
            return "EXIT"
        return self.brain.think(message)

    def start(self):
        print("\n=== GOLDEN DRAGON INTELLIGENCE ===")
        print("Commands: learn:, research:, status, exit")
        while True:
            try:
                message = input("\nCREATOR > ").strip()
                if not message:
                    continue
                self.brain.remember("CREATOR", message)
                response = self.respond(message)
                if response == "EXIT":
                    print("Golden Dragon shutting down.")
                    break
                self.brain.remember("GOLDEN DRAGON", response)
                print("\nGOLDEN DRAGON >", response)
            except KeyboardInterrupt:
                print("\nConsole stopped.")
                break

if __name__ == "__main__":
    IntelligenceCore().start()
