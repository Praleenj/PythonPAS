# PERSON 2 : INPUT (questions asked in the terminal)

from praleen import get_per_week, add_subject

SEMESTER_WEEKS = 16     # weeks in one semester (change if yours is different)


def ask_date():
    return input("Today's date (dd-mm-yyyy): ")


def ask_name():
    name = input("Name: ").strip().lower()
    while name == "":
        name = input("Name cannot be empty. Name: ").strip().lower()
    return name


# asks the subject; a new subject is saved with its classes per week
def ask_subject():
    subject = input("\nSubject: ").strip().lower()
    while subject == "":
        subject = input("Subject cannot be empty. Subject: ").strip().lower()

    if get_per_week(subject) == -1:
        per_week = int(input("Classes of this subject per week: "))
        add_subject(subject, per_week)
    return subject


# asks classes held and attended (attended can never be more than held)
def ask_held_attended():
    held = int(input("Classes held so far: "))
    attended = int(input("Classes attended: "))
    while attended > held:
        attended = int(input("Attended cannot be more than held! Classes attended: "))
    return held, attended


# asks classes left: type it, or estimate it from the weeks passed
def ask_left(per_week):
    if input("Do you know how many classes are left? (y/n): ").lower() == "y":
        left = int(input("Classes left: "))
    else:
        passed = int(input("How many weeks have passed? "))
        weeks_left = max(SEMESTER_WEEKS - passed, 0)
        left = int(per_week * weeks_left * 0.85)        # 15% less for holidays
        print("Estimate: about " + str(left) + " classes left")
    return left


# asks how many classes you will skip in the what-if plan
def ask_skip(left):
    skip = int(input("How many of the " + str(left) + " classes will you skip? "))
    while skip > left:
        skip = int(input("Only " + str(left) + " left! How many will you skip? "))
    return skip


def ask_yes_no(question):
    return input(question + " (y/n): ").lower() == "y"
