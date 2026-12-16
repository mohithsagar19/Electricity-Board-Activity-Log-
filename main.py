"""Menu for the Electricity Board Activity Log mini project."""

from datetime import datetime

import logger


def read_input(prompt):
    """Read one line and return None if the user cancels input."""
    try:
        return input(prompt).strip()
    except (EOFError, KeyboardInterrupt):
        print("\nInput cancelled. Returning to the menu.")
        return None


def read_required_text(prompt, field_name):
    """Read a field that must not be blank."""
    value = read_input(prompt)
    if value is None:
        return None

    try:
        if value == "":
            raise ValueError(field_name + " cannot be blank.")
    except ValueError as error:
        print("Input error:", error)
        return None

    return value


def display_activities(activities):
    """Print matching records, or explain when there are none."""
    if not activities:
        print("No activity records found.")
        return

    print("\nActivity records:")
    for line in activities:
        print(line.rstrip("\n"))


def get_activities():
    """Read the log and show a clear message if the file cannot be read."""
    try:
        return logger.read_activities()
    except (OSError, UnicodeError):
        print("Could not read electricity.txt. Check that it is in this project folder.")
        return None


def record_activity():
    """Ask for a user and action, then append one record."""
    user_name = read_required_text("User name: ", "User name")
    if user_name is None:
        return

    action = read_required_text("Action to record: ", "Action")
    if action is None:
        return

    try:
        logger.append_activity(user_name, action)
    except (OSError, UnicodeError):
        print("Could not save the activity. Check that electricity.txt is writable.")
        return

    print("Activity recorded with the current date and time.")


def show_all_activities():
    """Show every saved record."""
    activities = get_activities()
    if activities is not None:
        display_activities(activities)


def show_user_activities():
    """Show records for one user name."""
    user_name = read_required_text("User name to find: ", "User name")
    if user_name is None:
        return

    activities = get_activities()
    if activities is not None:
        matches = logger.filter_by_user(activities, user_name)
        display_activities(matches)


def show_date_activities():
    """Show records for one date in YYYY-MM-DD format."""
    date_text = read_required_text("Date (YYYY-MM-DD): ", "Date")
    if date_text is None:
        return

    try:
        date_value = datetime.strptime(date_text, "%Y-%m-%d")
        date_text = date_value.strftime("%Y-%m-%d")
    except ValueError:
        print("Input error: enter a valid date like 2026-12-05.")
        return

    activities = get_activities()
    if activities is not None:
        matches = logger.filter_by_date(activities, date_text)
        display_activities(matches)


def main():
    """Display the menu until the user chooses to exit."""
    while True:
        print("\nELECTRICITY BOARD ACTIVITY LOG")
        print("1. Record a new activity")
        print("2. View all activities")
        print("3. Filter activities by user")
        print("4. Filter activities by date")
        print("5. Exit")

        choice_text = read_input("Choose 1 to 5: ")
        if choice_text is None:
            print("Goodbye.")
            break

        try:
            choice = int(choice_text)
        except ValueError:
            print("Input error: enter a menu number from 1 to 5.")
            continue

        if choice == 1:
            record_activity()
        elif choice == 2:
            show_all_activities()
        elif choice == 3:
            show_user_activities()
        elif choice == 4:
            show_date_activities()
        elif choice == 5:
            print("Goodbye.")
            break
        else:
            print("Input error: choose a number from 1 to 5.")


if __name__ == "__main__":
    main()
