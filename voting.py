# voting.py - Event Voting System (Version 5: data saved in SQLite)

import sqlite3  # Python's built-in tool for working with SQLite databases

# The name of the database file. Python creates it automatically
# the first time the program runs.
DB_FILE = "voting.db"


def run_query(sql, params=(), fetch=False):
    """Run one SQL command on the database.

    sql    - the SQL command, written as text
    params - values to put in place of the ? marks (this keeps data safe)
    fetch  - True if we want rows back (used for SELECT commands)
    """
    conn = sqlite3.connect(DB_FILE)  # open the database file
    cursor = conn.execute(sql, params)  # run the command
    rows = cursor.fetchall() if fetch else None  # collect results if asked
    conn.commit()  # save any changes to the file
    conn.close()  # close the file
    return rows


def setup_database():
    """Create the tables if they don't exist yet."""
    # A table is like a spreadsheet: columns are fields, rows are records.
    # UNIQUE means no two contestants can have the same name.
    run_query("""
        CREATE TABLE IF NOT EXISTS contestants (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL UNIQUE,
            votes INTEGER NOT NULL DEFAULT 0
        )
    """)
    # This table remembers who has already voted.
    run_query("CREATE TABLE IF NOT EXISTS voters (name TEXT PRIMARY KEY)")


def get_contestants():
    """Return all contestants as a list of (id, name, votes), in the order added."""
    return run_query("SELECT id, name, votes FROM contestants ORDER BY id", fetch=True)


def add_contestant(name):
    """Add a new contestant with 0 votes."""
    name = name.strip().title()

    if name == "":
        print("Name cannot be empty.")
        return

    try:
        # The ? is replaced by the value in (name,). Never build SQL by
        # joining text yourself, because that allows "SQL injection" attacks.
        run_query("INSERT INTO contestants (name) VALUES (?)", (name,))
        print(f"{name} has been registered!")
    except sqlite3.IntegrityError:
        # The database refuses a duplicate name because of UNIQUE
        print(f"{name} is already registered.")


def show_contestants():
    """Print all registered contestants with a number beside each."""
    print("\nContestants:")
    for number, (contestant_id, name, votes) in enumerate(get_contestants(), start=1):
        print(f"{number}. {name}")


def cast_vote():
    """Let a voter vote once for a contestant."""
    contestants = get_contestants()

    if len(contestants) == 0:
        print("No contestants yet. Add some first.")
        return

    voter = input("Enter your name: ").strip().title()

    if voter == "":
        print("Name cannot be empty.")
        return

    # Ask the database whether this voter is already saved
    already = run_query("SELECT name FROM voters WHERE name = ?", (voter,), fetch=True)
    if already:  # a non-empty list means we found them
        print(f"Sorry {voter}, you have already voted.")
        return

    show_contestants()
    choice = input("Enter the number of your choice: ")

    if not choice.isdigit():
        print("Please type a number.")
        return

    number = int(choice)

    if 1 <= number <= len(contestants):
        contestant_id, name, votes = contestants[number - 1]
        # votes = votes + 1 adds one vote to what is already saved
        run_query("UPDATE contestants SET votes = votes + 1 WHERE id = ?", (contestant_id,))
        run_query("INSERT INTO voters (name) VALUES (?)", (voter,))
        print(f"Thank you {voter}! Vote recorded for {name}.")
    else:
        print("That number is not on the list.")


def show_results():
    """Show contestants ranked from most votes to least, then the winner."""
    # The database does the sorting for us: highest votes first,
    # and names in A-Z order when votes are equal.
    ranked = run_query(
        "SELECT name, votes FROM contestants ORDER BY votes DESC, name",
        fetch=True,
    )

    if len(ranked) == 0:
        print("No contestants yet.")
        return

    print("\n=== Results ===")
    for position, (name, votes) in enumerate(ranked, start=1):
        print(f"{position}. {name} - {votes} vote(s)")

    # COUNT(*) counts the rows in the voters table
    total_voters = run_query("SELECT COUNT(*) FROM voters", fetch=True)[0][0]
    print(f"Total voters: {total_voters}")

    top_votes = ranked[0][1]

    if top_votes == 0:
        print("\nNo votes have been cast yet.")
    else:
        winners = [name for name, votes in ranked if votes == top_votes]
        if len(winners) == 1:
            print(f"\nWinner: {winners[0]}")
        else:
            print(f"\nIt's a tie between: {', '.join(winners)}")


# --- Main program ---
setup_database()  # make sure the tables exist before anything else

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