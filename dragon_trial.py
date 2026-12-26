"""
THE DRAGON TRIAL - a debugging challenge

HOW THE GAME SHOULD WORK
1. You enter your name. You start with 100 HP and 2 potions.
2. The dragon starts with 80 HP.
3. Each turn, choose 1 (attack) or 2 (drink a potion).
4. An attack removes 10-20 HP from the dragon.
5. A potion restores 30 HP (never above 100) and is used up.
6. After your move, a living dragon attacks, removing 10-20 of your HP.
7. The turn number goes up by 1 each round.
8. The game ends when someone reaches 0 HP, and announces the winner.
"""
import random

MAX_HP = 100


def show_status(hero, dragon, turn):
    print(f"\n--- Turn {turn} ---")
    print(f"{hero['name']}: {hero['hp']} HP | Potions: {hero['potions']}")
    print(f"Dragon: {dragon['health']} HP")


def attack(target):
    damage = random.randint(10, 20)
    target["hp"] = damage
    print(f"A hit for {damage} damage!")


def drink_potion(hero):
    if hero["potions"] > 0:
        hero["hp"] += 30
        print("You drink a potion.")
    else:
        print("No potions left!")


def main():
    name = input("Enter your name: ")
    hero = {"name": name, "hp": MAX_HP, "potions": 2}
    dragon = {"hp": 80}
    turn = "1"

    while hero["hp"] > 0 and dragon["hp"] > 0
        show_status(hero, dragon, turn)
        choice = input("1) Attack  2) Potion: ")

        if choice == 1:
            attack(dragon)
        elif choice == 2:
            drink_potion(hero)
        else:
            print("You hesitate...")

        if dragon["hp"] > 0:
            print("The dragon strikes!")
            attack(hero)

        turn += 1

    if hero["hp"] > 0:
        print(f"\n{hero['name']} wins the trial!")
    else:
        print("\nThe dragon wins.")


main()
