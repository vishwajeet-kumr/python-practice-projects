def total_marks(marks):
    total = 0
    for mark in marks:
        total += mark
    return total


def average_marks(marks):
    return total_marks(marks) / len(marks)


def highest_marks(marks):
    return max(marks)


def lowest_marks(marks):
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


def status(marks):
    return all(mark >= 33 for mark in marks)


def main():

    marks = [85, 72, 91, 68, 89]
    max_marks = len(marks) * 100
    obtained = total_marks(marks)
    average = average_marks(marks)
    highest = highest_marks(marks)
    lowest = lowest_marks(marks)
    percent = percentage(obtained, max_marks)
    passed = status(marks)
    final_grade = grade(percent, passed)

    print("=========== RESULTS ===========")
    print("Student Name = Vishwajeet Kumar")
    print(f"Total Marks Obtained: {obtained}")
    print(f"Average Marks: {average:.2f}")
    print(f"Percentage Obtained: {percent:.2f}%")
    print(f"Highest Marks Obtained: {highest}")
    print(f"Lowest Marks Obtained: {lowest}")
    print(f"Grade Obtained: {final_grade}")
    print(f"Final Status: {'PASS' if passed else 'FAIL'}")


if __name__ == "__main__":
    main()
