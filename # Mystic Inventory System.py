# Mystic Inventory System
# Beginner Debugging Practice

shop_name = "The Enchanted Emporium"

inventory = { "Healing Potion": 10, "Mana Potion": 5, "Magic Crystal": 3, "Dragon Scale": 7 }

gold = 100

def display_inventory():
    print("\n==== SHOP INVENTORY ====")
    print("Welcome to", shop_name)

    for item, quantity in inventory.items():
        print(item, "-", quantity, "available")

def add_item():
    item = input("Enter item name: ")
    quantity = int(input("Enter quantity:"))

    inventory[item] = quantity
    print(item, "has been added!")

def remove_item():
    item = input("What item do you want to remove? ")

    if item in inventory:
        del inventory[item]
        print(item, "removed successfully!")
    else:
        print("Item not found!")

def check_gold():
    print("\nYour current gold:", gold)

def purchase_item():
    global gold

    item = input("What would you like to purchase? ")
    price = 15

    if item in inventory:
        if gold > price:
            inventory[item] -= 1
            gold -= price
            print("Purchase Successful!")
        else:
            print("Not enough gold!")
    else:
        print("The item doesn't exist!")

def main_menu():
    while True:
        print("\n==== MYSTIC SHOP ====")
        print("1. View Inventory")
        print("2. Add Item")
        print("3. Remove Item")
        print("4. Check Gold")
        print("5. Purchase Item")
        print("6. Exit")

        choice = input("Select an option: ")

        if choice == "1":
            display_inventory()
        elif choice == "2":
            add_item()
        elif choice == "3":
            remove_item()
        elif choice == "4":
            check_gold()
        elif choice == "5":
            purchase_item()
        elif choice == "6":
            print("Thank you for visiting!")
            break
        else:
            print("Invalid Selection. Try again.")

main_menu()