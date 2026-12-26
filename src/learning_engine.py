import json
import os
from datetime import datetime

DATA_FILE = "dragon_learning.json"


class LearningEngine:

    def __init__(self):
        self.data = self.load()

    def load(self):
        if os.path.exists(DATA_FILE):
            try:
                with open(DATA_FILE, "r") as f:
                    return json.load(f)
            except (OSError, json.JSONDecodeError):
                pass

        return {
            "lessons": [],
            "improvements": [],
            "research": []
        }

    def save(self):
        temp = DATA_FILE + ".tmp"

        with open(temp, "w") as f:
            json.dump(self.data, f, indent=4)

        os.replace(temp, DATA_FILE)

    def add_lesson(self, lesson):
        self.data["lessons"].append({
            "date": datetime.now().isoformat(),
            "lesson": lesson
        })
        self.save()
        print("Lesson saved successfully.")

    def propose_improvement(self, idea):
        self.data["improvements"].append({
            "date": datetime.now().isoformat(),
            "idea": idea,
            "status": "PENDING APPROVAL"
        })
        self.save()
        print("Improvement proposal recorded.")
        print("No existing code was changed.")

    def add_research(self, research):
        self.data["research"].append({
            "date": datetime.now().isoformat(),
            "research": research
        })
        self.save()
        print("Research record saved.")

    def status(self):
        print("\n=== LEARNING ENGINE STATUS ===")
        print("Lessons:", len(self.data["lessons"]))
        print("Research records:", len(self.data["research"]))
        print("Improvement proposals:",
              len(self.data["improvements"]))
        print("Automatic code modification: DISABLED")
        print("Approval system: ENABLED")

    def start(self):
        print("\n================================")
        print("       GOLDEN DRAGON $")
        print("          KILL CRITIC")
        print("================================")
        print("       LEARNING ENGINE")
        print("--------------------------------")
        print("1. Record a lesson")
        print("2. Record research")
        print("3. Propose improvement")
        print("4. View status")
        print("5. Exit")
        
        while True:
            choice = input("\nCREATOR > ").strip()

            if choice == "1":
                self.add_lesson(
                    input("Enter lesson: ").strip()
                )

            elif choice == "2":
                self.add_research(
                    input("Enter research: ").strip()
                )

            elif choice == "3":
                self.propose_improvement(
                    input("Enter improvement: ").strip()
                )

            elif choice == "4":
                self.status()

            elif choice == "5":
                self.save()
                print("Learning data saved.")
                break

            else:
                print("Please select 1, 2, 3, 4 or 5.")


if __name__ == "__main__":
    LearningEngine().start()
