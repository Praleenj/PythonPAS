# ATTENDANCE RISK TRACKER - MAIN PROGRAM (run this file)
#   praleen.py -> files (read, save, history)
#   ayan.py    -> input (questions in the terminal)
#   sourav.py  -> calculation and risk reports

from praleen import get_per_week, student_has_data, save_record, add_history
from ayan import ask_date, ask_name, ask_subject, ask_held_attended, ask_left, ask_skip, ask_yes_no
from sourav import show_report, show_what_if, show_full_report, show_history

print("===== ATTENDANCE RISK TRACKER =====")
today = ask_date()
name = ask_name()

again = True
if student_has_data(name):
    print("Saved data found for " + name + ".")
    if ask_yes_no("View full report?"):
        show_full_report(name)
    if ask_yes_no("View history?"):
        show_history(name)
    again = ask_yes_no("Enter / update a subject now?")

while again:
    subject = ask_subject()
    per_week = get_per_week(subject)
    held, attended = ask_held_attended()
    left = ask_left(per_week)

    save_record(name, subject, held, attended, left)
    percent, risk = show_report(name, subject, held, attended, left)
    add_history(today, name, subject, percent, risk)

    if left > 0 and ask_yes_no("\nTry a what-if bunk plan?"):
        skip = ask_skip(left)
        show_what_if(held, attended, left, skip)

    again = ask_yes_no("\nAdd another subject?")

show_full_report(name)
print("\nAll data saved. Bye!")
