import csv as c
import math as m
import random as r
import datetime as d
#import messenger add-on


# MAIN MENU

def main():
    # Keeps the main menu running.
    A = True

    #Loop Iterates Indefinitely
    while A:

        print()
        print("========== PET TASK MANAGER ==========")
        print("1.) Load Tasks")
        print("2.) Save Tasks")
        print("3.) Display Tasks")
        print("4.) Display Pending Tasks")
        print("5.) Display Overdue Tasks")
        print("6.) Mark Tasks Complete")
        print("7.) Create Daily Summary")
        print("======================================")
        print()

        # Gets the user's menu choice.
        selection = input("Input: ")

        # Secretly checks if any pending tasks have become overdue.
        update_overdue_tasks()

        if selection == "1":
            load_tasks()

        elif selection == "2":
            save_tasks()

        elif selection == "3":
            display_tasks()

        elif selection == "4":
            display_pending_tasks()

        elif selection == "5":
            display_overdue_tasks()

        elif selection == "6":
            mark_tasks_complete()

        elif selection == "7":
            create_daily_summary()

        else:
            print()
            print("Selection Remains Invalid. Try Again.")


# OVERDUE TASK UPDATE

def update_overdue_tasks():
    # Reads all current tasks from the CSV file.
    with open("pet_tasks.csv", "r", newline="") as file:
        data = list(c.DictReader(file))

    # Gets the current date and time.
    current_time = d.datetime.now()

    # Checks every task to see if its due date has passed.
    for row in data:
        due_time = d.datetime.strptime(
            row["due_datetime"],
            "%Y-%m-%d %H:%M"
        )

        # Changes pending tasks to overdue when needed.
        if row["status"] == "Pending" and current_time > due_time:
            row["status"] = "Overdue"

    # Rewrites the CSV with the updated task statuses.
    with open("pet_tasks.csv", "w", newline="") as file:

        fieldnames = [
            "task_id",
            "pet_name",
            "task_type",
            "assigned_to",
            "due_datetime",
            "status",
            "notes",
            "completed_at"
        ]

        writer = c.DictWriter(file, fieldnames=fieldnames)

        writer.writeheader()
        writer.writerows(data)

# LOAD / SEARCH TASK

def load_tasks():
    # Loads all tasks so they can be searched.
    with open("pet_tasks.csv", "r", newline="") as file:
        data = list(c.DictReader(file))

    while True:
        print()
        print("========== TASK SEARCH ==========")

        ID_enter = input("Enter your task ID: ")

        # Keeps track of whether an exact ID was found.
        found = False

        # Searches for an exact task ID.
        for row in data:
            if ID_enter == row["task_id"]:
                print()
                print("Task Found!")
                print("-------------------------------")
                print(row)

                found = True
                return

        # If an exact ID was not found, find the closest ID.
        if found == False:
            averages_row = []

            for row in data:
                # Breaks both IDs into individual digits.
                characters_row = [
                    char for char in row["task_id"]
                ]

                characters_ID_Enter = [
                    char for char in ID_enter
                ]

                # Stores the error between each digit.
                error = [0, 0, 0, 0, 0]

                i = 0

                # Compares each digit of the entered ID
                # with each digit of the stored task ID.
                while i < len(characters_row):
                    error[i] = abs(
                        int(characters_ID_Enter[i])
                        - int(characters_row[i])
                    )

                    i += 1

                # Finds the average error for this task ID.
                average_error = sum(error) / len(error)

                averages_row.append(
                    [average_error, row["task_id"]]
                )

            # Chooses the task ID with the smallest average error.
            expected_search = min(averages_row)

            print()
            print(
                "Were you trying to find",
                expected_search[1],
                "? If not try again"
            )

# SAVE NEW TASK

def save_tasks():
    # Opens the CSV in append mode so a new task can be added.
    with open("pet_tasks.csv", "a", newline="") as file:
        fieldnames = [
            "task_id",
            "pet_name",
            "task_type",
            "assigned_to",
            "due_datetime",
            "status",
            "notes",
            "completed_at"
        ]

        writer = c.DictWriter(
            file,
            fieldnames=fieldnames
        )

        print()
        print("========== CREATE NEW TASK ==========")
        print()

        # Gets basic information about the task.
        pet_name = input("Pet Name: ")
        task_type = input("What is the task? ")
        notes = input("Any Additional Notes: ")
        name = input("What is your name? ")

        print()
        print("----- Due Date -----")

        # Gets each part of the due date separately.
        month = int(input("Month: "))
        day = int(input("Day: "))
        year = int(input("Year: "))
        hour = int(input("Hour (0-23): "))
        minute = int(input("Minute: "))

        # Combines the date information into the CSV date format.
        date = (
            f"{year:04d}-{month:02d}-{day:02d} "
            f"{hour:02d}:{minute:02d}"
        )

        # Creates the new task.
        new_task = {
            "task_id": int(
                "".join(
                    str(r.randint(1, 9))
                    for i in range(5)
                )
            ),
            "pet_name": pet_name,
            "task_type": task_type,
            "assigned_to": name,
            "due_datetime": date,
            "status": "Pending",
            "notes": notes,
            "completed_at": "None"
        }

        # Adds the new task to the CSV.
        writer.writerow(new_task)

        print()
        print("Task Saved!")
        print("--------------------------------------")


# -----------------------------------------------------
# DISPLAY ALL TASKS
# -----------------------------------------------------

def display_tasks():
    # Reads every row in the task file.
    with open("pet_tasks.csv", "r", newline="") as file:
        reader = c.reader(file)

        # Skips the CSV header row.
        next(reader)

        print()
        print("========== ALL TASKS ==========")

        # Displays every task in an easier-to-read format.
        for row in reader:
            print()
            print("-------------------------------")
            print("Task ID:      ", row[0])
            print("Pet:          ", row[1])
            print("Task:         ", row[2])
            print("Assigned To:  ", row[3])
            print("Due:          ", row[4])
            print("Status:       ", row[5])
            print("Notes:        ", row[6])
            print("Completed At: ", row[7])

        print("-------------------------------")
        print()


# -----------------------------------------------------
# DISPLAY PENDING TASKS
# -----------------------------------------------------

def display_pending_tasks():
    # Reads each task and displays only pending tasks.
    with open("pet_tasks.csv", "r", newline="") as file:

        print()
        print("========== PENDING TASKS ==========")

        for row in c.DictReader(file):
            if row["status"] == "Pending":
                print()
                print("-------------------------------")
                print("Task ID:      ", row["task_id"])
                print("Pet:          ", row["pet_name"])
                print("Task:         ", row["task_type"])
                print("Assigned To:  ", row["assigned_to"])
                print("Due:          ", row["due_datetime"])
                print("Status:       ", row["status"])
                print("Notes:        ", row["notes"])

        print("-------------------------------")
        print()


# -----------------------------------------------------
# DISPLAY OVERDUE TASKS
# -----------------------------------------------------

def display_overdue_tasks():
    # Reads each task and displays only overdue tasks.
    with open("pet_tasks.csv", "r", newline="") as file:

        print()
        print("========== OVERDUE TASKS ==========")

        for row in c.DictReader(file):
            if row["status"] == "Overdue":
                print()
                print("-------------------------------")
                print("Task ID:      ", row["task_id"])
                print("Pet:          ", row["pet_name"])
                print("Task:         ", row["task_type"])
                print("Assigned To:  ", row["assigned_to"])
                print("Due:          ", row["due_datetime"])
                print("Status:       ", row["status"])
                print("Notes:        ", row["notes"])

        print("-------------------------------")
        print()


# -----------------------------------------------------
# MARK TASK COMPLETE
# -----------------------------------------------------

def mark_tasks_complete():
    # Loads all tasks so one can be marked as complete.
    with open("pet_tasks.csv", "r", newline="") as file:
        data = list(c.DictReader(file))

    while True:
        print()
        print("========== COMPLETE TASK ==========")

        ID_enter = input("Enter your task ID: ")

        # Keeps track of whether the exact task ID was found.
        found = False

        # Searches for the entered task ID.
        for row in data:
            if ID_enter == row["task_id"]:
                found = True

                # Checks if the task was already completed.
                if row["completed_at"] == "complete":
                    print()
                    print("You Already Marked This As Complete")

                else:
                    # Marks the task as complete.
                    row["completed_at"] = "complete"

                break

        # If the ID was not found, run the closest-ID search.
        if found == False:
            averages_row = []

            for row in data:
                # Breaks both IDs into individual digits.
                characters_row = [
                    char for char in row["task_id"]
                ]

                characters_ID_Enter = [
                    char for char in ID_enter
                ]

                # Stores the error for each digit.
                error = [0, 0, 0, 0, 0]

                i = 0

                # Compares each digit of the two IDs.
                while i < len(characters_row):
                    error[i] = abs(
                        int(characters_ID_Enter[i])
                        - int(characters_row[i])
                    )

                    i += 1

                # Finds the average error for this ID.
                average_error = sum(error) / len(error)

                averages_row.append(
                    [average_error, row["task_id"]]
                )

            # Finds the closest task ID.
            expected_search = min(averages_row)

            print()
            print(
                "Were you trying to find",
                expected_search[1],
                "? If not try again"
            )

    # Saves the updated task information back to the CSV.
    with open("pet_tasks.csv", "w", newline="") as file:
        fieldnames = [
            "task_id",
            "pet_name",
            "task_type",
            "assigned_to",
            "due_datetime",
            "status",
            "notes",
            "completed_at"
        ]

        writer = c.DictWriter(
            file,
            fieldnames=fieldnames
        )

        writer.writeheader()
        writer.writerows(data)

#---------------------------------

# Bellow is a hidden messanger function for future sever applications
#This function messages and warns users (contacting via phone numbers and messengers) on their dates and tasks lateness

#Pseudo Code layout:
# def messenger():
#     with open("pet_tasks.csv", "r", newline="") as file:
#         data = list(c.DictReader(file))
#
#     our_date = d.datetime.now()
#
#     # Checks each task once, then the function ends.
#     for row in data:
#         due_time = d.datetime.strptime(
#             row["due_datetime"],
#             "%Y-%m-%d %H:%M"
#         )
#
#         days_left = (due_time - our_date).days
#
#         # Sends a warning when the task is 2 days away.
#         if days_left == 2:
#             t.text(
#                 int(row["phone_number"]),
#                 "Dear ", row["assigned_to"],
#                 ". Your task: ", row["task_type"],
#                 " is due in 2 days!!!"
#             )
#
#         # Sends a warning when the task is overdue.
#         if due_time < our_date:
#             t.text(
#                 int(row["phone_number"]),
#                 "Dear ", row["assigned_to"],
#                 ". Your task: ", row["task_type"],
#                 " is overdue!!!"
#             )



if __name__ == "__main__":
    main()