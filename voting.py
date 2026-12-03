# voting.py - Event Voting System (Version 2: voting added)

# A dictionary stores each contestant's name and their vote count.
# Example: {"Joy": 2, "Brian": 1}
contestants = {}


def add_contestant(name):
    """Add a new contestant with 0 votes."""
    # .strip() removes extra spaces, .title() turns "joy" into "Joy"
    name = name.strip().title()

    if name == "":
        print("Name cannot be empty.")
    elif name in contestants:
        print(f"{name} is already registered.")
    else:
        contestants[name] = 0  # start with zero votes
        print(f"{name} has been registered!")


def show_contestants():
    """Print all registered contestants with a number beside each."""
    print("\nContestants:")
    for number, name in enumerate(contestants, start=1):
        print(f"{number}. {name}")


def cast_vote():
    """Let someone vote for a contestant by typing their number."""
    # If nobody is registered, there is nothing to vote for.
    if len(contestants) == 0:
        print("No contestants yet. Add some first.")
        return  # leave the function early

    show_contestants()
    choice = input("Enter the number of your choice: ")

    # .isdigit() is True only if the text is made of digits, like "2"
    if not choice.isdigit():
        print("Please type a number.")
        return

    number = int(choice)  # turn the text "2" into the number 2
    names = list(contestants)  # a list of names, in order

    # Check the number is between 1 and the number of contestants
    if 1 <= number <= len(names):
        name = names[number - 1]  # lists start counting at 0, so subtract 1
        contestants[name] += 1  # add one vote
        print(f"Vote recorded for {name}!")
    else:
        print("That number is not on the list.")


# --- Main program ---
while True:
    print("\n=== Event Voting System ===")
    print("1. Add contestant")
    print("2. Show contestants")
    print("3. Vote")
    print("4. Quit")

    choice = input("\nChoose an option (1-4): ")

    if choice == "1":
        add_contestant(input("Contestant name: "))
    elif choice == "2":
        show_contestants()
    elif choice == "3":
        cast_vote()
    elif choice == "4":
        print("Goodbye!")
        break
    else:
        print("Invalid choice, try again.")