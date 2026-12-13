print("===================================")
print("     STUDENT GRADE ANALYZER        ")
print("===================================")


subjects = ["Python", "Math", "Computer Science", "English", "Statistics"]

def get_marks(subject):
    while True:
        try:
            mark = float(input(f"Enter marks for {subject} (0-100): "))
            if 0 <= mark <= 100:
                return mark
            else:
                print("Please enter a mark between 0 and 100.")
        except ValueError:
            print("Invalid input. Please enter a number.")


def calaculate_total(marks):
    return sum(marks)


def calculate_average(total):
    return total / len(subjects)


def calculate_grade(average):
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
    else:
        return "F"


def check_result(marks):
    for mark in marks:
        if mark < 35:
            return "Fail"
    return "Pass"

def generate_report(student):
    print("\n---------- STUDENT REPORT -----------")
    print("Name:", student["name"])
    for subject, mark in zip(subjects, student["marks"]):
        print(f"{subject}: {mark}")

    print("Total:", student["total"], "/", len(subjects) * 100)
    print("Average:", round(student["average"], 2))
    print("Grade:", student["grade"])
    print("Result:", student["result"])
    print("-------------------------------------")

def main():
    students = []
    while True:
        name = input("\nEnter student name: ").strip()
        if not name:
            print("Student name cannot be empty.")
            continue

        marks = []
        for subject in subjects:
            mark = get_marks(subject)
            marks.append(mark)

        total = calaculate_total(marks)
        average = calculate_average(total)
        grade = calculate_grade(average)
        result = check_result(marks)

        student = {
            "name": name,
            "marks": marks,
            "total": total,
            "average": average,
            "grade": grade,
            "result": result
        }
        students.append(student)
        generate_report(student)

        choice = input("\nDo you want to enter another student? (y/n): ").lower()
        if choice != 'y':
            break

    print("\nTotal students analyzed:", len(students))
if __name__ == "__main__":
    main()