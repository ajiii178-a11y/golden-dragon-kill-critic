import json
import os
from datetime import datetime

PROJECT = "GOLDEN DRAGON $ KILL CRITIC"
MEMORY = "dragon_memory.json"


class GoldenDragon:

    def __init__(self):
        self.history = []
        self.load_memory()

    def load_memory(self):
        if os.path.exists(MEMORY):
            try:
                with open(MEMORY, "r") as f:
                    self.history = json.load(f)
            except (OSError, json.JSONDecodeError):
                self.history = []

    def save_memory(self):
        with open(MEMORY, "w") as f:
            json.dump(self.history, f, indent=4)

    def remember(self, speaker, message):
        self.history.append({
            "time": datetime.now().isoformat(),
            "speaker": speaker,
            "message": message
        })
        self.save_memory()

    def think(self, message):
        text = message.lower()

        if any(x in text for x in ["hello", "hi", "hey"]):
            return "Hello, Creator. Golden Dragon is listening."

        if "android" in text or "a05" in text:
            return (
                "Android Intelligence requested. "
                "Ready to study Android architecture, "
                "device administration and authorised recovery."
            )

        if "firewall" in text:
            return (
                "Security Intelligence requested. "
                "Ready to study firewall architecture, "
                "defensive weaknesses and authorised testing."
            )

        if "password" in text or "hotspot" in text:
            return (
                "Access Recovery requested. "
                "Let's investigate legitimate device-owner "
                "recovery and supported authentication methods."
            )

        if "improve" in text or "learn" in text:
            return (
                "Learning Engine requested. "
                "Ready to review feedback, study knowledge "
                "and prepare improvements for testing."
            )

        if "status" in text:
            return (
                "Conversational Brain: ACTIVE\n"
                "Persistent Memory: ACTIVE\n"
                "Learning Foundation: READY\n"
                "Android Intelligence: PLANNED\n"
                "Security Intelligence: PLANNED"
            )

        return (
            "I have recorded your message, Creator. "
            "Tell me more so I can understand your objective."
        )

    def start(self):
        print("\n================================")
        print(PROJECT)
        print("CONVERSATIONAL INTELLIGENCE")
        print("================================")
        print("Type exit to return to the terminal.\n")

        while True:
            try:
                message = input("CREATOR > ").strip()

                if message.lower() == "exit":
                    print("Memory saved. Goodbye, Creator.")
                    break

                if not message:
                    continue

                self.remember("CREATOR", message)
                answer = self.think(message)
                self.remember("GOLDEN DRAGON", answer)

                print("\nGOLDEN DRAGON >", answer, "\n")

            except KeyboardInterrupt:
                print("\nSaving memory...")
                break


if __name__ == "__main__":
    GoldenDragon().start()
