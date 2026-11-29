# PERSON 1 : FILES
# Reads and writes the 3 csv files (keep them in the same folder):
#   subjects.csv          -> subject, classes per week
#   attendance_record.csv -> latest numbers of every student
#   history.csv           -> log of every entry
# Note: do not type commas in names.

SUBJECTS_HEAD = "subject,classes_per_week\n"
RECORD_HEAD = "student,subject,held,attended,left\n"
HISTORY_HEAD = "date,student,subject,percent,risk\n"


# read a csv file and give back its rows (heading is skipped)
def read_rows(filename, heading):
    try:
        file = open(filename, "r")
    except FileNotFoundError:           # file not there -> make it
        file = open(filename, "w")
        file.write(heading)
        file.close()
        return []
    rows = []
    for line in file.readlines()[1:]:
        rows.append(line.strip().split(","))
    file.close()
    return rows


# write the heading and all rows into a csv file
def write_rows(filename, heading, rows):
    file = open(filename, "w")
    file.write(heading)
    for row in rows:
        file.write(",".join(row) + "\n")
    file.close()


# classes per week of a subject (-1 if the subject is new)
def get_per_week(subject):
    for row in read_rows("subjects.csv", SUBJECTS_HEAD):
        if row[0] == subject:
            return int(row[1])
    return -1


# save a new subject in subjects.csv
def add_subject(subject, per_week):
    rows = read_rows("subjects.csv", SUBJECTS_HEAD)
    rows.append([subject, str(per_week)])
    write_rows("subjects.csv", SUBJECTS_HEAD, rows)


# does this student already have saved data? (True or False)
def student_has_data(name):
    for row in read_rows("attendance_record.csv", RECORD_HEAD):
        if row[0] == name:
            return True
    return False


# save a student's subject (replace the old line if it exists)
def save_record(name, subject, held, attended, left):
    rows = read_rows("attendance_record.csv", RECORD_HEAD)
    new_rows = []
    for row in rows:
        if not (row[0] == name and row[1] == subject):
            new_rows.append(row)
    new_rows.append([name, subject, str(held), str(attended), str(left)])
    write_rows("attendance_record.csv", RECORD_HEAD, new_rows)


# add one line to the history (old lines are never erased)
def add_history(date, name, subject, percent, risk):
    read_rows("history.csv", HISTORY_HEAD)      # makes the file if missing
    file = open("history.csv", "a")
    file.write(date + "," + name + "," + subject + "," + str(round(percent, 1)) + "," + risk + "\n")
    file.close()
