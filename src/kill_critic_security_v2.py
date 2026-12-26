import os
import json
import py_compile
import shutil
from datetime import datetime


class KillCritic:

    VERSION = "3.0"
    MEMORY = "kill_critic_advanced_memory.json"
    PROPOSALS = "kill_critic_code_proposals.json"
    BACKUP_DIR = "kill_critic_backups"

    def __init__(self):
        self.creator_mode = False
        self.memory = self.load(self.MEMORY, {
            "research": [],
            "lessons": [],
            "findings": [],
            "capability_gaps": [],
            "improvements": [],
            "checkpoints": []
        })
        self.proposals = self.load(self.PROPOSALS, [])

    def timestamp(self):
        return datetime.now().isoformat(timespec="seconds")

    def load(self, filename, default):
        if os.path.exists(filename):
            try:
                with open(filename) as f:
                    return json.load(f)
            except (OSError, json.JSONDecodeError):
                print("Warning: memory file could not be read.")
        return default

    def save(self):
        self.write_json(self.MEMORY, self.memory)
        self.write_json(self.PROPOSALS, self.proposals)

    def write_json(self, filename, data):
        temporary = filename + ".tmp"
        with open(temporary, "w") as f:
            json.dump(data, f, indent=4)
        os.replace(temporary, filename)

    def record(self, category, information):
        self.memory[category].append({
            "information": information,
            "date": self.timestamp()
        })
        self.save()

    # --------------------------------
    # CREATOR CONTROL
    # --------------------------------

    def activate_creator(self):
        self.creator_mode = True
        print("\nCREATOR MODE ACTIVATED")
        print("Creator programming interface enabled.")
        print("Instructions will be recorded and explained.")

    # --------------------------------
    # CYBERSECURITY RESEARCH
    # --------------------------------

    def cybersecurity_research(self):
        print("\nCYBERSECURITY RESEARCH ENGINE")

        subjects = [
            "Firewall architecture",
            "Network security",
            "Android security architecture",
            "Authentication technologies",
            "Documented vulnerabilities",
            "Security configuration weaknesses",
            "Defensive penetration testing",
            "Controlled attack simulation",
            "Vulnerability verification",
            "Security remediation"
        ]

        for subject in subjects:
            print("[RESEARCH]", subject)

        self.record("research", subjects)

    # --------------------------------
    # ANDROID RECOVERY
    # --------------------------------

    def android_recovery(self):
        print("\nANDROID DEVICE RECOVERY")

        tasks = [
            "Identify device model and Android version",
            "Diagnose inaccessible settings",
            "Identify required permissions",
            "Investigate owner-authorised administration",
            "Check accessible saved Wi-Fi credentials",
            "Investigate legitimate account recovery",
            "Protect existing personal data",
            "Investigate non-destructive recovery first",
            "Keep factory reset as a last resort"
        ]

        for task in tasks:
            print("[RECOVERY]", task)

        self.record("findings", tasks)

    # --------------------------------
    # SELF-IMPROVEMENT ENGINE
    # --------------------------------

    def identify_gap(self):
        print("\nCAPABILITY GAP ANALYSIS")

        gap = input(
            "What capability is currently missing? "
        ).strip()

        if not gap:
            return

        self.record("capability_gaps", gap)

        print("\nCapability gap recorded.")
        print("A development proposal can now be created.")

    def learn_lesson(self):
        print("\nLEARNING ENGINE")

        lesson = input(
            "Enter research, lesson or test result: "
        ).strip()

        if lesson:
            self.record("lessons", lesson)
            print("Lesson saved to persistent memory.")

    def improve_capabilities(self):
        print("\nSELF-IMPROVEMENT ENGINE")

        print("1. Review capability gaps")
        print("2. Record new research")
        print("3. Create improvement proposal")

        choice = input("Selection: ").strip()

        if choice == "1":
            for index, gap in enumerate(
                self.memory["capability_gaps"], 1
            ):
                print(index, gap["information"])

        elif choice == "2":
            self.learn_lesson()

        elif choice == "3":
            self.create_proposal()

    # --------------------------------
    # CREATOR PROGRAMMING
    # --------------------------------

    def create_proposal(self):
        print("\nCREATOR PROGRAMMING INTERFACE")

        feature = input(
            "Describe the programming change you want: "
        ).strip()

        reason = input(
            "Why should Kill Critic have this capability? "
        ).strip()

        if not feature:
            print("No programming request entered.")
            return

        proposal = {
            "id": len(self.proposals) + 1,
            "feature": feature,
            "reason": reason,
            "status": "awaiting review",
            "created": self.timestamp(),
            "approval": False
        }

        self.proposals.append(proposal)
        self.save()

        print("\nPROGRAMMING PROPOSAL CREATED")
        print("Requested feature:", feature)
        print("Reason:", reason)
        print("Status: Awaiting creator review.")
        print("No existing code has been changed.")

    def review_proposals(self):
        print("\nPROGRAMMING PROPOSALS")

        if not self.proposals:
            print("No proposals available.")
            return

        for proposal in self.proposals:
            print("\nProposal:", proposal["id"])
            print("Feature:", proposal["feature"])
            print("Reason:", proposal["reason"])
            print("Status:", proposal["status"])

    # --------------------------------
    # SAFE CODE BACKUP AND TESTING
    # --------------------------------

    def backup_project(self):
        os.makedirs(self.BACKUP_DIR, exist_ok=True)

        files = [
            "main.py",
            "conversation.py",
            "learning_engine.py",
            "kill_critic.py",
            "kill_critic_security.py"
        ]

        copied = []

        for filename in files:
            if os.path.isfile(filename):
                destination = os.path.join(
                    self.BACKUP_DIR, filename
                )
                shutil.copy2(filename, destination)
                copied.append(filename)

        self.record("checkpoints", {
            "files_backed_up": copied,
            "date": self.timestamp()
        })

        print("\nBackup completed.")
        for filename in copied:
            print("[BACKUP]", filename)

    def test_python_file(self):
        filename = input(
            "Python filename to check: "
        ).strip()

        if not filename.endswith(".py"):
            print("Please provide a Python filename.")
            return

        if not os.path.isfile(filename):
            print("File not found.")
            return

        try:
            py_compile.compile(filename, doraise=True)
            print("Syntax test passed.")
            print("The file was not executed or modified.")
        except py_compile.PyCompileError as error:
            print("Syntax test failed:")
            print(error)

    # --------------------------------
    # CONVERSATIONAL CREATOR INTERFACE
    # --------------------------------

    def creator_chat(self):
        print("\nKILL CRITIC CREATOR CONVERSATION")
        print("Describe a capability or programming change.")
        print("Type exit to leave.")

        while True:
            message = input("\nCreator: ").strip()

            if message.lower() == "exit":
                break

            if not message:
                continue

            self.record("improvements", {
                "creator_request": message,
                "status": "recorded for development"
            })

            print("\nKILL CRITIC:")
            print("Creator request received.")
            print("Request saved for development review.")
            print("Use Creator Programming to create a proposal.")
            print("No existing code was silently changed.")

    # --------------------------------
    # SYSTEM STATUS
    # --------------------------------

    def status(self):
        print("\nKILL CRITIC SYSTEM STATUS")
        print("Version:", self.VERSION)
        print("Creator Mode:", self.creator_mode)

        for category, entries in self.memory.items():
            print(category + ":", len(entries))

        print("Programming proposals:", len(self.proposals))

    # --------------------------------
    # MAIN INTERFACE
    # --------------------------------

    def run(self):

        print("\n===================================")
        print("            KILL CRITIC")
        print("   ADVANCED CYBERSECURITY CORE")
        print("   SELF-IMPROVEMENT ENGINE")
        print("===================================")

        while True:

            print("\n1. Activate Creator Mode")
            print("2. Cybersecurity Research")
            print("3. Android Recovery Intelligence")
            print("4. Self-Improvement")
            print("5. Creator Programming")
            print("6. Creator Conversation")
            print("7. Review Programming Proposals")
            print("8. Back Up Existing Project")
            print("9. Test Python File")
            print("10. System Status")
            print("11. Save and Exit")

            choice = input("\nCreator selection: ").strip()

            if choice == "1":
                self.activate_creator()

            elif choice == "2":
                self.cybersecurity_research()

            elif choice == "3":
                self.android_recovery()

            elif choice == "4":
                self.improve_capabilities()

            elif choice == "5":
                if self.creator_mode:
                    self.create_proposal()
                else:
                    print("Activate Creator Mode first.")

            elif choice == "6":
                if self.creator_mode:
                    self.creator_chat()
                else:
                    print("Activate Creator Mode first.")

            elif choice == "7":
                self.review_proposals()

            elif choice == "8":
                self.backup_project()

            elif choice == "9":
                self.test_python_file()

            elif choice == "10":
                self.status()

            elif choice == "11":
                self.save()
                print("Memory and proposals saved.")
                print("KILL CRITIC offline.")
                break

            else:
                print("Unknown selection.")


if __name__ == "__main__":
    KillCritic().run()
