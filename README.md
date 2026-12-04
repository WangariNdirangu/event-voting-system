# Event Voting System

A command-line voting app for game nights, talent shows and competitions, built with Python and SQLite.

## Features
- Register contestants
- Cast votes (one vote per person)
- Live results with ranking and winner
- Tie detection
- Data saved in a SQLite database, so nothing is lost when the program closes
![Results screen](Screenshots/Results.png)
## Requirements
- Python 3.8 or newer (no extra packages needed)

## How to run
1. Clone the repository:
   ```
   git clone https://github.com/WangariNdirangu/event-voting-system.git
   cd event-voting-system
   ```
2. Start the program:
   ```
   python voting.py
   ```

## How to use
Choose an option from the menu:
1. Add contestant
2. Show contestants
3. Vote
4. Show results
5. Quit

## What I learned
- Python functions, loops, sets and dictionaries
- Storing and querying data with SQL (SQLite)
- Validating user input
- Using Git and GitHub with small daily commits

## Limitations and future improvements
- Voters are identified by name only, so someone could type a different name to vote twice. A real system would use unique voter codes or logins.
- Voting categories (for example "Best Dancer", "Best Singer")
- A web interface with Flask
- Automated tests

## Author
Built by Joy as part of my programming portfolio.