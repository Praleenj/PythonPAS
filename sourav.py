# PERSON 3 : CALCULATION AND RISK REPORT

from praleen import read_rows, RECORD_HEAD, HISTORY_HEAD

MIN_PERCENT = 75       # minimum attendance required


# ---------------- CALCULATIONS ----------------

def get_percentage(held, attended):
    if held == 0:
        return 0
    return attended * 100 / held


# how many of the remaining classes must be attended to reach 75%
# (gives left + 1 if even attending all of them is not enough)
def classes_needed(held, attended, left):
    need = 0
    while (attended + need) * 100 < MIN_PERCENT * (held + left) and need <= left:
        need = need + 1
    return need


def get_risk(need, left):
    if need > left:
        return "DANGER"
    elif need == 0:
        return "SAFE"
    elif need == left:
        return "HIGH RISK"
    elif left - need <= 2:
        return "MEDIUM RISK"
    else:
        return "LOW RISK"


# ---------------- REPORTS ----------------

# report of ONE subject (gives back percent and risk for the history)
def show_report(name, subject, held, attended, left):
    percent = get_percentage(held, attended)
    best = get_percentage(held + left, attended + left)
    need = classes_needed(held, attended, left)
    risk = get_risk(need, left)

    print("\n------------------------------")
    print(name + " | " + subject)
    print("Attendance now        : " + str(round(percent, 1)) + "%")
    print("Best possible         : " + str(round(best, 1)) + "%")
    if need > left:
        print("Must attend           : impossible to reach 75%")
    else:
        print("Must attend (of " + str(left) + ")  : " + str(need))
        print("Can skip              : " + str(left - need))
    print("RISK                  : " + risk)
    print("------------------------------")
    return percent, risk


# what-if: you skip some of the remaining classes and attend all the others
def show_what_if(held, attended, left, skip):
    final = get_percentage(held + left, attended + left - skip)
    print("Final attendance will be " + str(round(final, 1)) + "%")
    if final >= MIN_PERCENT:
        print("Still OK (75% or more).")
    else:
        print("BELOW 75% -> attendance shortage!")


# report of ALL subjects of one student + overall
def show_full_report(name):
    print("\n======== FULL REPORT of " + name + " ========")
    total_held = 0
    total_attended = 0
    total_left = 0
    for row in read_rows("attendance_record.csv", RECORD_HEAD):
        if row[0] == name:
            held = int(row[2])
            attended = int(row[3])
            left = int(row[4])
            show_report(name, row[1], held, attended, left)
            total_held = total_held + held
            total_attended = total_attended + attended
            total_left = total_left + left
    if total_held > 0:
        need = classes_needed(total_held, total_attended, total_left)
        print("OVERALL: " + str(round(get_percentage(total_held, total_attended), 1)) + "% -> " + get_risk(need, total_left))


def show_history(name):
    print("\n--- HISTORY of " + name + " ---")
    found = False
    for row in read_rows("history.csv", HISTORY_HEAD):
        if row[1] == name:
            print(row[0] + " | " + row[2] + " | " + row[3] + "% | " + row[4])
            found = True
    if not found:
        print("No history yet.")
