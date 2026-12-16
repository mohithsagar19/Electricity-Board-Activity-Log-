"""Functions for adding and finding electricity office activity records."""

from datetime import datetime


# The log file stays in the same folder as this project.
LOG_FILE = "electricity.txt"


def append_activity(user_name, action):
    """Add one new activity to the end of the log file."""
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    # Replace the separator so one activity always stays on one line.
    user_name = user_name.strip().replace("|", "/")
    action = action.strip().replace("|", "/")

    # Mode "a" means append: existing lines are kept as they are.
    with open(LOG_FILE, "a", encoding="utf-8") as file:
        file.write(timestamp + " | " + user_name + " | " + action + "\n")


def read_activities():
    """Return every line from the log file."""
    with open(LOG_FILE, "r", encoding="utf-8") as file:
        return file.readlines()


def filter_by_user(activities, user_name):
    """Return lines recorded by the requested user."""
    matches = []

    for line in activities:
        fields = line.rstrip("\n").split(" | ", 2)
        if len(fields) == 3 and fields[1].casefold() == user_name.casefold():
            matches.append(line)

    return matches


def filter_by_date(activities, date_text):
    """Return lines whose timestamp starts with the requested date."""
    matches = []

    for line in activities:
        fields = line.rstrip("\n").split(" | ", 2)
        if len(fields) == 3 and fields[0].startswith(date_text):
            matches.append(line)

    return matches
