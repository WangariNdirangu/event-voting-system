# voting.py - Event Voting System (Version 3: results added)

contestants = {}


def add_contestant(name):
    """Add a new contestant with 0 votes."""
    name = name.strip().title()

    if name == "":
        print("Name cannot be empty.")
    elif name in contestants:
        print(f"{name} is already registered.")
    else:
        contestants[name] = 0
        print(f"{name} has been registered!")


def show_contestants():
    """Print all registered contestants with a number beside each."""
    print("\nContestants:")
    for number, name in enumerate(contestants, start=1):
        print(f"{number}. {name}")


def cast_vote():
    """Let someone vote for a contestant by typing their number."""
    if len(contestants) == 0:
        print("No contestants yet. Add some first.")
        return

    show_contestants()
    choice = input("Enter the number of your choice: ")

    if not choice.isdigit():
        print("Please type a number.")
        return

    number = int(choice)
    names = list(contestants)

    if 1 <= number <= len(names):
        name = names[number - 1]
        contestants[name] += 1
        print(f"Vote recorded for {name}!")
    else:
        print("That number is not on the list.")


def show_results():
    """Show contestants ranked from most votes to least, then the winner."""
    if len(contestants) == 0:
        print("No contestants yet.")
        return

    # sorted() puts the contestants in order. key=... says "sort by the
    # vote count", and reverse=True puts the highest first
    ranked = sorted(contestants.items(), key=lambda item: item[1], reverse=True)

    print("\n=== Results ===")
    for position, (name, votes) in enumerate(ranked, start=1):
        print(f"{position}. {name} - {votes} vote(s)")

    top_votes = ranked[0][1]  # the highest vote count

    if top_votes == 0:
        print("\nNo votes have been cast yet.")
    else:
        # Collect everyone with the highest count (more than one = a tie)
        winners = [name for name, votes in ranked if votes == top_votes]
        if len(winners) == 1:
            print(f"\nWinner: {winners[0]}")
        else:
            print(f"\nIt's a tie between: {', '.join(winners)}")


# --- Main program ---
while True:
    print("\n=== Event Voting System ===")
    print("1. Add contestant")
    print("2. Show contestants")
    print("3. Vote")
    print("4. Show results")
    print("5. Quit")

    choice = input("\nChoose an option (1-5): ")

    if choice == "1":
        add_contestant(input("Contestant name: "))
    elif choice == "2":
        show_contestants()
    elif choice == "3":
        cast_vote()
    elif choice == "4":
        show_results()
    elif choice == "5":
        print("Goodbye!")
        break
    else:
        print("Invalid choice, try again.")