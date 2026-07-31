from ui import display_title
from game import start_game

while True:
    display_title()

    choice = input("\nEnter your choice (1-3): ")

    if choice == "1":
        start_game()
        break

    elif choice == "2":
        print("\nRules will be added in the next step.")
        input("\nPress Enter to return to the menu...")

    elif choice == "3":
        print("\nThanks for playing!")
        break

    else:
        print("\nInvalid choice.")
        input("Press Enter to continue...")