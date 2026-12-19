from data.human_generator import load_character

def initialize_game():
    survivor = load_character("Stray.json")
    survivor.show_all()

def main_loop():
    initialize_game()

if __name__ == "__main__":
    main_loop()