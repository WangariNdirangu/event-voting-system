# voting.py - Event Voting System (Version 1: terminal)

# A dictionary stores each contestant's name and their vote count.
# Example: {"Joy": 0, "Brian": 0}
contestants = {}


def add_contestant(name):
    """Add a new contestant with 0 votes."""
    # .strip() removes extra spaces, .title() turns "joy" into "Joy"
    name = name.strip().title()

    # Check that the name isn't empty or already registered
    if name == "":
        print("Name cannot be empty.")
    elif name in contestants:
        print(f"{name} is already registered.")
    else:
        contestants[name] = 0  # start with zero votes
        print(f"{name} has been registered!")


def show_contestants():
    """Print all registered contestants."""
    print("\nContestants:")
    # enumerate gives us a number (starting at 1) for each name
    for number, name in enumerate(contestants, start=1):
        print(f"{number}. {name}")


# --- Main program ---
# This loop keeps running until the user chooses to quit.
while True:
    print("\n=== Event Voting System ===")
    print("1. Add contestant")
    print("2. Show contestants")
    print("3. Quit")

    choice = input("Choose an option: ")

    if choice == "1":
        add_contestant(input("Contestant name: "))
    elif choice == "2":
        show_contestants()
    elif choice == "3":
        print("Goodbye!")
        break  # exit the loop
    else:
        print("Invalid choice, try again.")