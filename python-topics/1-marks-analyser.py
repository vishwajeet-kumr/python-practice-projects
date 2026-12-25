# Student Marks Analyzer

PASSING_MARKS = 33
MAX_MARKS_PER_SUB = 100

def total_marks(marks: list[int]) -> int:
    return sum(marks)

def average_marks(marks: list[int]) -> float:
    return total_marks(marks) / len(marks)

def highest_marks(marks: list[int]) -> int:
    return max(marks)

def lowest_marks(marks: list[int]) -> int:
    return min(marks)


def percentage(marks_obtained, maximum_marks):
    percent = (marks_obtained / maximum_marks) * 100
    return percent

def grade(percent, passed):
    if not passed:
        return "F"
    if percent >= 90:
        return "A+"
    elif percent >= 80:
        return "A"
    elif percent >= 70:
        return "B"
    elif percent >= 60:
        return "C"
    elif percent >= 50:
        return "D"
    elif percent >= 33:
        return "E"
    else:
        return "F"


def status(marks: list[int]) -> bool:
    return all(mark >= PASSING_MARKS for mark in marks)

def get_student_name():
    while True:
        student_name = input("Write the name of Student: ").strip().title()

        if not student_name:
            print("Student Name Can't be Empty")
            continue

        if any(char.isdigit() for char in student_name):
            print("Name Must not contain any Digits.")
            continue

        return student_name


def get_subject_count():
    while True:
        try:
            count = int(input("Enter the Number of Subjects: "))
            if count > 0:
                return count
            print("Number of subjects must above 0.")
        except ValueError:
            print("Enter valid number of subjects.")


def get_marks(number_of_subjects: int) -> dict[str, int]:
    subjects: dict[str, int] = {}

    for i in range(number_of_subjects):
        while True:
            subject = input(f"Enter Subjects {i+1}: ").strip().title()
            if not subject:
                print("Subject Can't be Empty: ")
                continue
            if subject in subjects:
                print("Subject Already Exists.")
                continue
            break

        while True:
            try:
                marks = int(input("Enter Marks: "))
                if 0 <= marks <= MAX_MARKS_PER_SUB:
                    break
                print("Enter the valid Whole Number between [0, 100].")
            except ValueError:
                print("Enter a Valid Number.")
        subjects[subject] = marks
    return subjects


def main():

    student_name = get_student_name()
    number_of_subjects = get_subject_count()
    subjects = get_marks(number_of_subjects)
    marks = list(subjects.values())

    failed_sub = [
        sub.title() for sub, marks in subjects.items() if marks < PASSING_MARKS
    ]

    max_marks = len(marks) * MAX_MARKS_PER_SUB
    obtained = total_marks(marks)
    average = average_marks(marks)
    highest = highest_marks(marks)
    lowest = lowest_marks(marks)
    percent = percentage(obtained, max_marks)
    passed = status(marks)
    final_grade = grade(percent, passed)

    highest_sub_marks = max(subjects, key=lambda k: subjects[k])
    lowest_sub_marks = min(subjects, key=lambda k: subjects[k])

    print("=========== RESULTS ===========")
    print(f"Student Name = {student_name}")

    print("\n======= SUBJECT WISE MARKS =======")
    for sub, mks in subjects.items():
        print(f"{sub:<20} {mks}/100")
    print("=====================================")

    print(f"Total Marks Obtained: {obtained}/{max_marks}")
    print(f"Average Marks: {average:.2f}")
    print(f"Percentage Obtained: {percent:.2f}%")
    print(f"Highest Marks Obtained: {highest_sub_marks}: ({highest})")
    print(f"Lowest Marks Obtained: {lowest_sub_marks}: ({lowest})")
    print(f"Grade Obtained: {final_grade}")
    if failed_sub:
        print(f"Failed Subjects: {','.join(failed_sub)}")
        print(f"Number of Failed Subjects: {len(failed_sub)}")
    print(f"Final Status: {'PASS' if passed else 'FAIL'}")


if __name__ == "__main__":
    main()
