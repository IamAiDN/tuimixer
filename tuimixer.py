import subprocess
import json

def get_sinks():
    pactl_result = subprocess.run(["pactl", "-f", "json", "list", "sinks"], capture_output=True, text= True)
    pactl_result_split = json.loads(pactl_result.stdout)

    final_ids = []
    final_descriptions = []

    for result in pactl_result_split:
        sink_id = str(result["index"])
        sink_desc = str(result["description"])
        descriptions = sink_desc
        ids = sink_id
        print(f"ID: {ids} Name: {descriptions}")
        final_ids.append(ids)
        final_descriptions.append(descriptions)

    return final_ids, final_descriptions

def get_input():
    user_choice = input()
    print(f"You picked: {user_choice}")
    return user_choice

def set_sink(final_ids, final_descriptions, user_choice):
    if user_choice in final_ids:
        print("Choice exists")
        subprocess.run(["pactl", "set-default-sink", user_choice])
        print("Sink should have changed")
    else:
        print("That didnt work, enter a number from the list of ID's")
        new_choice = get_input()
        set_sink(final_ids, final_descriptions, new_choice)

ids, descriptions = get_sinks()
print("\n")
print("Select your sink: ")
choice = get_input()
set_sink(ids, descriptions, choice)
