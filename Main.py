"""
Student Grade Analyzer
----------------------
Enter marks for several students and get a performance report:
total, average, grade, pass/fail, class statistics and grade distribution.

Concepts used: variables, data types, conditionals, loops,
functions, lists and dictionaries.
"""

MAX_MARK = 100
PASS_MARK = 40  # a student must score at least this in EVERY subject to pass


# ---------- Input helpers ----------
def get_int(prompt, min_value, max_value):
    """Keep asking until the user enters a whole number in range."""
    while True:
        try:
            value = int(input(prompt))
            if min_value <= value <= max_value:
                return value
            print(f"  Please enter a number between {min_value} and {max_value}.")
        except ValueError:
            print("  Invalid input. Please enter a whole number.")


def get_name(prompt):
    """Keep asking until a non-empty name is entered."""
    while True:
        name = input(prompt).strip()
        if name:
            return name.title()
        print("  Name cannot be empty.")


def get_subjects():
    """Ask how many subjects there are and what they are called."""
    count = get_int("Number of subjects (1-10): ", 1, 10)
    subjects = []
    for i in range(1, count + 1):
        subjects.append(get_name(f"  Name of subject {i}: "))
    return subjects


def get_student(subjects):
    """Collect one student's name and marks. Returns a dictionary."""
    name = get_name("\nStudent name: ")
    marks = {}
    for subject in subjects:
        marks[subject] = get_int(f"  {subject} marks (0-{MAX_MARK}): ", 0, MAX_MARK)
    return {"name": name, "marks": marks}


# ---------- Calculation functions ----------
def calculate_grade(average):
    """Convert an average percentage into a letter grade."""
    if average >= 90:
        return "A+"
    elif average >= 80:
        return "A"
    elif average >= 70:
        return "B"
    elif average >= 60:
        return "C"
    elif average >= 50:
        return "D"
    elif average >= PASS_MARK:
        return "E"
    return "F"


def analyze_student(student, subjects):
    """Add total, average, grade, status and failed subjects to a student."""
    marks = student["marks"]
    total = sum(marks.values())
    average = total / len(subjects)
    failed = [s for s, m in marks.items() if m < PASS_MARK]

    student["total"] = total
    student["average"] = round(average, 2)
    student["grade"] = calculate_grade(average) if not failed else "F"
    student["status"] = "FAIL" if failed else "PASS"
    student["failed_subjects"] = failed
    return student


def class_summary(students, subjects):
    """Return class-level statistics as a dictionary."""
    ranked = sorted(students, key=lambda s: s["total"], reverse=True)
    passed = [s for s in students if s["status"] == "PASS"]

    grade_count = {}
    for s in students:
        grade_count[s["grade"]] = grade_count.get(s["grade"], 0) + 1

    subject_avg = {}
    for subject in subjects:
        subject_total = sum(s["marks"][subject] for s in students)
        subject_avg[subject] = round(subject_total / len(students), 2)

    return {
        "ranked": ranked,
        "topper": ranked[0],
        "lowest": ranked[-1],
        "class_average": round(sum(s["average"] for s in students) / len(students), 2),
        "pass_count": len(passed),
        "fail_count": len(students) - len(passed),
        "pass_percentage": round(len(passed) / len(students) * 100, 1),
        "grade_count": grade_count,
        "subject_avg": subject_avg,
    }


# ---------- Display functions ----------
def print_student_report(student, subjects):
    print("\n" + "=" * 45)
    print(f"Report Card: {student['name']}")
    print("=" * 45)
    for subject in subjects:
        mark = student["marks"][subject]
        flag = "  <-- below pass mark" if mark < PASS_MARK else ""
        print(f"  {subject:<20} {mark:>3}/{MAX_MARK}{flag}")
    print("-" * 45)
    print(f"  Total   : {student['total']}/{MAX_MARK * len(subjects)}")
    print(f"  Average : {student['average']}%")
    print(f"  Grade   : {student['grade']}")
    print(f"  Status  : {student['status']}")


def print_class_report(summary, subjects):
    print("\n" + "#" * 45)
    print("CLASS PERFORMANCE SUMMARY")
    print("#" * 45)

    print("\nRank list:")
    print(f"  {'Rank':<6}{'Name':<18}{'Total':<8}{'Avg %':<8}{'Grade':<7}Status")
    for rank, s in enumerate(summary["ranked"], start=1):
        print(f"  {rank:<6}{s['name']:<18}{s['total']:<8}{s['average']:<8}"
              f"{s['grade']:<7}{s['status']}")

    top, low = summary["topper"], summary["lowest"]
    print(f"\nTopper         : {top['name']} ({top['total']} marks)")
    print(f"Lowest scorer  : {low['name']} ({low['total']} marks)")
    print(f"Class average  : {summary['class_average']}%")
    print(f"Passed / Failed: {summary['pass_count']} / {summary['fail_count']} "
          f"({summary['pass_percentage']}% pass rate)")

    print("\nSubject averages:")
    for subject, avg in summary["subject_avg"].items():
        print(f"  {subject:<20} {avg}")

    print("\nGrade distribution:")
    for grade in ["A+", "A", "B", "C", "D", "E", "F"]:
        count = summary["grade_count"].get(grade, 0)
        if count:
            print(f"  {grade:<3} {'*' * count} ({count})")


# ---------- Sample data (for quick demo) ----------
def load_sample_data():
    subjects = ["Maths", "Science", "English"]
    raw = {
        "Asha": [92, 88, 95],
        "Ravi": [67, 72, 58],
        "Meena": [35, 60, 48],
        "Kiran": [78, 81, 69],
    }
    students = [
        {"name": name, "marks": dict(zip(subjects, scores))}
        for name, scores in raw.items()
    ]
    return subjects, students


# ---------- Main program ----------
def main():
    print("=" * 45)
    print("      STUDENT GRADE ANALYZER")
    print("=" * 45)
    print("1. Enter data manually")
    print("2. Use sample data (demo)")
    choice = get_int("Choose an option (1-2): ", 1, 2)

    if choice == 2:
        subjects, students = load_sample_data()
    else:
        subjects = get_subjects()
        count = get_int("Number of students (1-50): ", 1, 50)
        students = [get_student(subjects) for _ in range(count)]

    for student in students:
        analyze_student(student, subjects)
        print_student_report(student, subjects)

    summary = class_summary(students, subjects)
    print_class_report(summary, subjects)
    print("\nThank you for using Student Grade Analyzer!")


if __name__ == "__main__":
    main()
