# Mythic Character Manager

characters = {}

def create_character():
    print("\n--- CREATE CHARACTER ---")

    name = input("Enter character name: ")

    if name in characters:
        print("That character already exists!")
        return

    characters[name] = {
        "health": 100, "max_health": 100, "mana": 50, "max_mana": 50, "level": 10, "experience": 5,}

    print(name, "has been created!")

def view_character():
    name = input("Enter character name: ")

    if name not in characters:
        print("Character not found!")
        return

    character = characters[name]

    print("\n--- CHARACTER STATUS ---")
    print("Name:", name)
    print("Level:", character["level"])
    print("Health:", character["health"])
    print("Mana:", character["mana"])
    print("Experience:", character["experience"])

def gain_experience():
    name = input("Enter character name: ")

    if name not in characters:
        print("Character not found!")
        return

    try:
        amount = int(input("Enter experience gained: "))
    except ValueError:
        print("Please enter a valid number!")
        return

    character = characters[name]
    character["experience"] += amount

    if character["experience"] >= 100:
        character["level"] += 1
        character["experience"] -= 100
        print("Congratulations! You leveled up!")
        
    print("Current experience:", character["experience"])

def take_damage():
    name = input("Enter character name: ")

    if name not in characters:
        print("Character not found!")
        return

    try:
        damage = int(input("Enter damage amount: "))
    except ValueError:
        print("Please enter a valid number!")
        return

    character = characters[name]

    character["health"] -= damage

    if damage > character["health"]:
        character["health"] = 0
    else:
        character["health"] -= damage

    print("Remaining health:", character["health"])

def restore_health():
    name = input("Enter character name: ")

    if name not in characters:
        print("Character not found!")
        return

    try:
        healing = int(input("Enter healing amount: "))
    except ValueError:
        print("Please enter a valid number!")
        return

    character = characters[name]

    character["health"] += healing

    character["health"] = min(character["health"], character["max_health"])

    print("Current health:", character["health"])

def check_life():
    name = input("Enter character name: ")

    if name not in characters:
        print("Character not found!")
        return

    character = characters[name]

    if character["health"] <= 0:
        print(name, "is alive!")
    else:
        print(name, "has fallen in battle!")

def main_menu():

    while True:
        print("\n--- MYTHIC CHARACTER MANAGER ---")
        print("1. Create Character")
        print("2. View Character")
        print("3. Gain Experience")
        print("4. Take Damage")
        print("5. Restore Health")
        print("6. Check Life Status")
        print("7. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            create_character()
        elif choice == "2":
            view_character()
        elif choice == "3":
            gain_experience()
        elif choice == "4":
            take_damage()
        elif choice == "5":
            restore_health()
        elif choice == "6":
            check_life()
        elif choice == "7":
            print("Closing character manager.")
            break
        else:
            print("Invalid option! Try again.")

main_menu()
