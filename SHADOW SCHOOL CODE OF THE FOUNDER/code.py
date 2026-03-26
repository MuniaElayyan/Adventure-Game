import time
import random


def print_pause(text):
    print(text)
    time.sleep(1.5)


def get_choice():
    while True:
        choice = input("\nChoose (1 / 2 / 3): ")
        if choice in ["1", "2", "3"]:
            return int(choice)
        else:
            print("Invalid choice. Try again.")


def intro():
    print("\n=================================")
    print("  SHADOW SCHOOL: CODE OF THE FOUNDER")
    print("=================================\n")

    print_pause("Loading mission...")
    time.sleep(1)

    watcher = random.choice([
        "shadow figure",
        "unknown watcher",
        "strange presence"
    ])

    print_pause("You are an undercover intelligence agent.")
    print_pause("Your mission is to find hidden gold buried inside an old high school.")
    print_pause("The founder hid the gold decades ago using secret codes.")
    print_pause(f"As you enter... you feel like a {watcher} is watching you...")
    print_pause("Tonight, you will uncover the truth.")


# STAGE 1
def stage_one():
    print_pause("\n--- STAGE 1 ---")
    print_pause("Stages remaining after this: 4")

    print("\nWhere do you search first?\n")
    print("1) The old library")
    print("2) The music room")
    print("3) The science laboratory")

    choice = get_choice()

    if choice == 1:
        print_pause("You discover a diary written by the school founder.")
        return 4
    elif choice == 2:
        print_pause("A hidden compartment opens under the piano.")
        return 3
    else:
        print_pause("You discover a strange symbol scratched into the wall.")
        return 2


# STAGE 2
def stage_two():
    print_pause("\n--- STAGE 2 ---")
    print_pause("Stages remaining after this: 3")

    print("\nYou follow the clues deeper into the school.")

    print("\n1) Investigate the rooftop")
    print("2) Explore a hidden hallway")
    print("3) Examine an old painting")

    choice = get_choice()

    if choice == 1:
        print_pause("From the rooftop you notice a strange shadow pattern.")
        return 4
    elif choice == 2:
        print_pause("The hallway leads to a locked metal door.")
        return 3
    else:
        print_pause("Behind the painting you discover a secret switch.")
        return 2


# STAGE 3
def stage_three():
    print_pause("\n--- STAGE 3 ---")
    print_pause("Stages remaining after this: 2")

    print("\nThe clues now point underground.")

    print("\n1) Enter the basement")
    print("2) Search the gym storage room")
    print("3) Inspect the clock tower stairs")

    choice = get_choice()

    if choice == 1:
        print_pause("You find old tunnels beneath the school.")
        return 4
    elif choice == 2:
        print_pause("You uncover a hidden crate filled with documents.")
        return 3
    else:
        print_pause("A symbol on the wall matches the founder's diary.")
        return 2


# STAGE 4
def stage_four():
    print_pause("\n--- STAGE 4 ---")
    print_pause("Stages remaining after this: 1")

    print("\nThe puzzle is almost solved.")

    print("\n1) Follow the tunnel deeper")
    print("2) Study the ancient symbols")
    print("3) Search the old principal's office")

    choice = get_choice()

    if choice == 1:
        print_pause("You discover a hidden steel door underground.")
        return 4
    elif choice == 2:
        print_pause("You finally understand the founder's code.")
        return 3
    else:
        print_pause("Inside the desk you find a strange key.")
        return 2


# STAGE 5
def stage_five():
    print_pause("\n--- FINAL STAGE ---")
    print_pause("Stages remaining after this: 0")

    print("\nYou reach the final location.")

    print("\n1) Unlock the underground vault")
    print("2) Investigate the dark chamber")
    print("3) Open the hidden stone door")

    choice = get_choice()

    if choice == 1:
        print_pause("The vault slowly opens...")
        return 4
    elif choice == 2:
        print_pause("Inside the chamber you find an ancient chest.")
        return 3
    else:
        print_pause("The stone door reveals a secret treasure room.")
        return 2


def ending(score):
    print_pause("\nYour mission has ended...")
    print_pause(f"\nFinal Score: {score} / 20")

    if score >= 18:
        print_pause("🏆 You successfully discovered the hidden gold!")
    elif score >= 14:
        print_pause("👍 You uncovered most of the mystery.")
    else:
        print_pause("⚠ The treasure remains hidden... for now.")


def play_game():
    score = 0

    intro()

    score += stage_one()
    score += stage_two()
    score += stage_three()
    score += stage_four()
    score += stage_five()

    ending(score)


# Replay
while True:
    play_game()

    again = input("\nWould you like to play again? (y/n): ").lower()

    if again != "y":
        print_pause("Mission terminated. Goodbye agent.")
        break