import os
import sys

from kivy.app import App
from kivy.clock import Clock
from kivy.core.window import Window
from kivy.metrics import dp
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.gridlayout import GridLayout
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.uix.textinput import TextInput
from kivy.uix.scrollview import ScrollView

Window.clearcolor = (0.035, 0.035, 0.045, 1)

class GoldenDragonApp(App):

    def build(self):
        self.title = "Golden Dragon Kill Critic"

        # Keep all writable JSON data in Android private storage.
        os.makedirs(self.user_data_dir, exist_ok=True)
        os.chdir(self.user_data_dir)

        # Load the existing intelligence modules.
        source_dir = os.path.join(os.path.dirname(__file__), "src")
        sys.path.insert(0, source_dir)

        from intelligence_core import IntelligenceCore
        self.core = IntelligenceCore()

        self.root_layout = BoxLayout(
            orientation="vertical",
            padding=dp(16),
            spacing=dp(12)
        )

        self.show_splash()
        return self.root_layout

    def make_label(self, text, size=18, color=(1, 0.75, 0.15, 1)):
        return Label(
            text=text,
            font_size=sp(size),
            color=color,
            halign="center",
            valign="middle",
            size_hint_y=None,
            height=dp(45)
        )

    def make_button(self, text, callback):
        button = Button(
            text=text,
            size_hint_y=None,
            height=dp(52),
            background_normal="",
            background_color=(0.30, 0.20, 0.04, 1),
            color=(1, 0.82, 0.35, 1),
            font_size=sp(16)
        )
        button.bind(on_release=callback)
        return button

    def show_splash(self):
        self.root_layout.clear_widgets()
        self.root_layout.add_widget(Label(
            text="[b]GOLDEN DRAGON[/b]",
            markup=True,
            font_size=sp(34),
            color=(1, 0.72, 0.12, 1)
        ))
        self.root_layout.add_widget(Label(
            text="◈  KILL CRITIC  ◈\n\n"
                 "INTELLIGENCE • DEFENCE • CYBERSECURITY\n\n"
                 "CREATOR CONTROL",
            font_size=sp(17),
            color=(0.95, 0.85, 0.55, 1),
            halign="center"
        ))
        Clock.schedule_once(self.show_dashboard, 6)

    def show_dashboard(self, *args):
        self.root_layout.clear_widgets()

        self.root_layout.add_widget(self.make_label(
            "GOLDEN DRAGON KILL CRITIC", 22
        ))
        self.root_layout.add_widget(self.make_label(
            "CREATOR CONTROL DASHBOARD", 14
        ))

        grid = GridLayout(
            cols=2,
            spacing=dp(10),
            size_hint_y=None
        )
        grid.bind(minimum_height=grid.setter("height"))

        options = [
            ("CREATOR CHAT", self.open_chat),
            ("INTELLIGENCE STATUS", self.show_status),
            ("LEARNING LAB", self.open_learning),
            ("CYBERSECURITY", self.open_security),
            ("DEVICE RECOVERY", self.open_recovery),
            ("CREATOR PROPOSALS", self.open_proposals),
        ]

        for title, callback in options:
            grid.add_widget(self.make_button(title, callback))

        self.root_layout.add_widget(grid)
        self.root_layout.add_widget(self.make_label(
            "Existing intelligence modules connected", 13
        ))

    def show_status(self, *args):
        self.show_message(
            "INTELLIGENCE STATUS",
            self.core.respond("status")
        )

    def open_chat(self, *args):
        self.root_layout.clear_widgets()
        self.root_layout.add_widget(self.make_label("CREATOR CHAT", 22))

        self.chat_log = Label(
            text="Golden Dragon is ready.\n",
            color=(1, 1, 1, 1),
            size_hint_y=None,
            halign="left",
            valign="top"
        )
        self.chat_log.bind(
            texture_size=lambda obj, size:
            setattr(obj, "size", size)
        )

        scroll = ScrollView()
        scroll.add_widget(self.chat_log)
        self.root_layout.add_widget(scroll)

        self.message_input = TextInput(
            hint_text="Enter your instruction...",
            multiline=False,
            size_hint_y=None,
            height=dp(48)
        )
        self.root_layout.add_widget(self.message_input)
        self.root_layout.add_widget(
            self.make_button("SEND MESSAGE", self.send_message)
        )
        self.root_layout.add_widget(
            self.make_button("BACK TO DASHBOARD", self.show_dashboard)
        )

    def send_message(self, *args):
        message = self.message_input.text.strip()
        if not message:
            return

        try:
            self.core.brain.remember("CREATOR", message)
            response = self.core.respond(message)

            if response != "EXIT":
                self.core.brain.remember("GOLDEN DRAGON", response)

            self.chat_log.text += (
                "\nCREATOR: " + message +
                "\nGOLDEN DRAGON: " + str(response) + "\n"
            )
            self.message_input.text = ""

        except Exception as error:
            self.chat_log.text += "\nERROR: " + str(error) + "\n"

    def open_learning(self, *args):
        self.open_chat()
        self.chat_log.text += (
            "\nLEARNING LAB COMMANDS:\n"
            "learn: your lesson\n"
            "research: your research topic\n"
            "improve: your proposed improvement\n"
        )

    def open_security(self, *args):
        self.show_message(
            "CYBERSECURITY",
            "Security modules are being integrated.\n\n"
            "The existing project contains network and "
            "security assessment modules. Their actual "
            "functions must be connected and tested before "
            "being presented as operational."
        )

    def open_recovery(self, *args):
        self.show_message(
            "DEVICE RECOVERY",
            "Recovery module integration is pending.\n\n"
            "The existing recovery module currently provides "
            "recovery planning and menu functions, not a "
            "working universal password bypass."
        )

    def open_proposals(self, *args):
        proposals = self.core.critic.proposals
        if not proposals:
            message = "No improvement proposals recorded."
        else:
            message = "\n".join(
                str(item.get("feature", "Unnamed proposal"))
                + " — " + str(item.get("status", "Pending"))
                for item in proposals
            )
        self.show_message("CREATOR PROPOSALS", message)

    def show_message(self, heading, message):
        self.root_layout.clear_widgets()
        self.root_layout.add_widget(self.make_label(heading, 22))

        content = Label(
            text=str(message),
            color=(1, 1, 1, 1),
            halign="left",
            valign="top"
        )
        content.bind(
            texture_size=lambda obj, size:
            setattr(obj, "size", size)
        )

        scroll = ScrollView()
        scroll.add_widget(content)
        self.root_layout.add_widget(scroll)

        self.root_layout.add_widget(
            self.make_button("BACK TO DASHBOARD", self.show_dashboard)
        )


def sp(value):
    from kivy.metrics import sp as scale
    return scale(value)


if __name__ == "__main__":
    GoldenDragonApp().run()
