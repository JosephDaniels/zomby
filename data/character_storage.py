from entities.human import Human
import os, re, json
def save_character(human):
    os.makedirs("../characters", exist_ok=True)

    filename = re.sub(
        r"[^a-zA-Z0-9_-]",
        "_",
        human.name.strip()
    )

    if not filename:
        filename = "unnamed_character"

    filepath = os.path.join("./characters", filename + ".json")

    with open(filepath, "w", encoding="utf-8") as file:
        json.dump(vars(human), file, indent=4)

    print("Character saved to:", filepath)

def load_character(filename):
    filepath = os.path.join("./characters", filename)

    try:
        with open(filepath, "r", encoding="utf-8") as file:
            character_data = json.load(file)

        human = Human()

        for attribute, value in character_data.items():
            setattr(human, attribute, value)

        return human

    except FileNotFoundError:
        print("Character file not found.")
        return None
def get_saved_characters():
    os.makedirs("./characters", exist_ok=True)

    characters = []

    for filename in os.listdir("./characters"):
        if filename.endswith(".json"):
            characters.append(filename)

    return characters