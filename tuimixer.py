import subprocess
import json

from textual.app import App, ComposeResult
from textual.types import OptionListContent
from textual.widgets import Footer, Header, OptionList
from textual.widgets.option_list import Option
from textual.binding import Binding

sinks = []
current_default_sink = subprocess.run(["pactl", "get-default-sink"], capture_output=True, text=True)
clean_default_sink = current_default_sink.stdout.strip()

def get_sinks():
    sinks.clear()

    pactl_result = subprocess.run(["pactl", "-f", "json", "list", "sinks"], capture_output=True, text= True)
    pactl_result_split = json.loads(pactl_result.stdout)

    for result in pactl_result_split:
        sink_id = str(result["index"])
        sink_name = str(result["name"])
        sink_desc = str(result["description"])
        sink_is_muted = bool(result["mute"])
        sink_volume = str(result["volume"]["front-left"]["value_percent"])
        clean_volume = int(sink_volume.strip("%"))
        sink = {
            "id": sink_id,
            "name": sink_name,
            "description": sink_desc,
            "is_muted": sink_is_muted,
            "volume": clean_volume
        }
        sinks.append(sink)

def set_sink(user_choice):
    for sink in sinks:
        if sink["id"] == user_choice:
            print(f"Audio re-routed to {sink["description"]}")
            subprocess.run(["pactl", "set-default-sink", sink["name"]])

class Tuimix(App):
    BINDINGS = [
        Binding("right", "volume_up", "Volume +", priority= True),
        Binding("left", "volume_down", "Volume -", priority= True),
        Binding("m", "mute", "Mute"),
        Binding("r", "reset_vol", "Reset vol to 50%"),
        Binding("q", "quit", "Quit"),
    ]
    def compose(self) -> ComposeResult:
        yield Header()

        options = []
        for sink in sinks:
            filled = int(sink["volume"] / 5)
            empty = 20 - filled
            bar = ("━" * filled) + ("-" * empty)
            tick = "✓ " if sink["name"] == clean_default_sink else ""
            muted = "['MUTED'] " if sink["is_muted"] else ""
            options.append(Option(f"{tick}{muted}{sink['description']} \n {bar}", id=sink["id"]))

        yield OptionList(*options)
        yield Footer()

    def refresh_list(self) -> None:
        self_query = self.query_one(OptionList)
        self_query.clear_options()
        new_default = subprocess.run(["pactl", "get-default-sink"], capture_output=True, text=True)
        clean_new_default = new_default.stdout.strip()
        options = []
        for sink in sinks:
            filled = int(sink["volume"] / 5)
            empty = 20 - filled
            bar = ("━" * filled) + ("-" * empty)

            tick = "✓ " if sink["name"] == clean_new_default else ""
            muted = "['MUTED'] " if sink["is_muted"] else ""
            options.append(Option(f"{tick}{muted}{sink['description']} \n {bar}", id=sink["id"]))


        self_query.add_options(options)

    def on_option_list_option_selected(self, event: OptionList.OptionSelected) -> None:
        set_sink(event.option_id)
        self.refresh_list()

    def action_volume_up(self) -> None:
        option_list = self.query_one(OptionList)
        if option_list.highlighted_option is None: return
        selected_id = option_list.highlighted_option.id
        saved_index = option_list.highlighted

        for sink in sinks:
            if sink["id"] == selected_id:
                subprocess.run(["pactl", "set-sink-volume", sink["name"], "+5%"])

        get_sinks()
        self.refresh_list()
        option_list.highlighted = saved_index

    def action_volume_down(self) -> None:
        option_list = self.query_one(OptionList)
        if option_list.highlighted_option is None: return
        selected_id = option_list.highlighted_option.id
        saved_index = option_list.highlighted

        for sink in sinks:
            if sink["id"] == selected_id:
                subprocess.run(["pactl", "set-sink-volume", sink["name"], "-5%"])

        get_sinks()
        self.refresh_list()
        option_list.highlighted = saved_index

    def action_mute(self) -> None:
        option_list = self.query_one(OptionList)
        if option_list.highlighted_option is None: return
        selected_id = option_list.highlighted_option.id
        saved_index = option_list.highlighted

        for sink in sinks:
            if sink["id"] == selected_id:
                subprocess.run(["pactl", "set-sink-mute", sink["name"], "toggle"])

        get_sinks()
        self.refresh_list()
        option_list.highlighted = saved_index

    def action_reset_vol(self) -> None:
        option_list = self.query_one(OptionList)
        if option_list.highlighted_option is None: return
        selected_id = option_list.highlighted_option.id
        saved_index = option_list.highlighted

        for sink in sinks:
            if sink["id"] == selected_id:
                subprocess.run(["pactl", "set-sink-volume", sink["name"], "50%"])

        get_sinks()
        self.refresh_list()
        option_list.highlighted = saved_index

get_sinks()
Tuimix().run()
