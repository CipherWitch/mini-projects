# The Keeper Archives
# Developer Challenge

known_artifacts = {
    1001: {"name": "Moonstone", "type": "Crystal", "quantity": 5, "rarity": "Legendary", "description": "Holds lunar energy"},
    1002: {"name": "Dragon Scale", "type": "Material", "quantity": 12, "rarity": "Rare", "description": "Scale from an Ancient Dragon"},
    1003: {"name": "Tiger's Eye", "type": "Gemstone", "quantity": 7, "rarity": "Common", "description": "Protects the wearer from evil spirits"},
    1004: {"name": "Copper", "type": "Material", "quantity": 2, "rarity": "Uncommon", "description": "Currency used in trade"},
    1005: {"name": "Nightshade", "type": "Potion", "quantity": 0, "rarity": "Legendary", "description": "Health potion that restores 25 HP"}
}

next_artifact_id = 1006

def find_artifact_id(name):
    for artifact_id, details in known_artifacts.items():
        if details["name"].lower() == name.lower():
            return artifact_id

    return None

def display_artifacts():
    print("\n==== KNOWN ARTIFACTS ====")

    for details in known_artifacts.values():
        print(f"{details['name']} - {details['quantity']} available")

def add_artifact():
    artifact = input("Enter artifact name: ")
    artifact_id = find_artifact_id(artifact)

    if artifact_id is not None:
        print(artifact, "already exists in the archive.")
        print("1. Update quantity")
        print("2. Edit artifact details")
        print("3. Cancel")

        choice = input("Select an option: ")

        if choice == "1":
            quantity = int(input("Enter new quantity: "))
            known_artifacts[artifact_id]["quantity"] = quantity
            print(artifact, "quantity has been updated.")
        elif choice == "2":
            edit_artifact_details(artifact_id)
        elif choice == "3":
            print("Adding artifact cancelled.")
        else:
            print("Invalid selection. Adding artifact cancelled.")
        return

    quantity = int(input("Enter quantity: "))
    artifact_type = input("Enter artifact type: ")
    rarity = input("Enter artifact rarity: ")
    description = input("Enter artifact description: ")

    global next_artifact_id
    artifact_id = next_artifact_id
    next_artifact_id += 1
    known_artifacts[artifact_id] = {
        "name": artifact,
        "type": artifact_type,
        "quantity": quantity,
        "rarity": rarity,
        "description": description
    }
    print(artifact, "has been added to the archive.")

def edit_artifact_details(artifact_id):
    artifact_type = input("Enter new artifact type: ")
    rarity = input("Enter new artifact rarity: ")
    description = input("Enter new artifact description: ")

    known_artifacts[artifact_id]["type"] = artifact_type
    known_artifacts[artifact_id]["rarity"] = rarity
    known_artifacts[artifact_id]["description"] = description
    print(known_artifacts[artifact_id]["name"], "details have been updated.")

def remove_artifact():
    artifact = input("What artifact should be removed? ")
    artifact_id = find_artifact_id(artifact)

    if artifact_id is not None:
        del known_artifacts[artifact_id]
        print(artifact, "has been removed from the archive.")
    else:
        print("Artifact not found.")

def search_artifact():
    artifact = input("What artifact should be found? ")
    artifact_id = find_artifact_id(artifact)

    if artifact_id is None:
        print("Artifact not found.")
        return

    details = known_artifacts[artifact_id]
    print("\n==== ARTIFACT DETAILS ====")
    print("Name:", details["name"])
    print("Type:", details["type"])
    print("Quantity:", details["quantity"])
    print("Rarity:", details["rarity"])
    print("Description:", details["description"])

def update_artifact_quantity():
    artifact = input("What artifact quantity should be updated? ")
    artifact_id = find_artifact_id(artifact)

    if artifact_id is None:
        print("Artifact not found.")
        return

    quantity = int(input("Enter new quantity: "))
    known_artifacts[artifact_id]["quantity"] = quantity
    print(artifact, "quantity has been updated.")

def main_menu():
    while True:
        print("\n==== THE KEEPER ARCHIVES ====")
        print("1. View Known Artifacts")
        print("2. Add Artifact")
        print("3. Remove Artifact")
        print("4. Search Artifact")
        print("5. Update Artifact Quantity")
        print("6. Exit")

        choice = input("Select an option: ")

        if choice == "1":
            display_artifacts()
        elif choice == "2":
            add_artifact()
        elif choice == "3":
            remove_artifact()
        elif choice == "4":
            search_artifact()
        elif choice == "5":
            update_artifact_quantity()
        elif choice == "6":
            print("The archive is now closed.")
            break
        else:
            print("Invalid selection. Try again.")

main_menu()