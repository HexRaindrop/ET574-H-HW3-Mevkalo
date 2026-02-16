#tasks A too D

import sys
from typing import List, Tuple

# Task A-D
def task_a_to_d() -> None:
    # list of three students named Jon, Kim and Lee
    students = ['Jon', 'Kim', 'Lee']
    # add Sara and Miko after the list is created
    students.extend(['Sara', 'Miko'])
    # change Jon to John
    students[0] = 'John'

    # function to print ‘Hi name’ for each student in the list
    def greet_students(students: List[str]) -> None:
        for student in students:
            print(f'Hi {student}')
        # print total number of students
        print(f'Total students: {len(students)}')

    # call the function
    greet_students(students)


# Shared analysis helper used by multiple tasks
def analyze_summary(students: List[str], gpas: List[float], scholarship_threshold: float = 3.5) -> None:
    if not students or not gpas:
        print("No student data available.")
        return

    average_gpa = sum(gpas) / len(gpas)
    highest_gpa = max(gpas)
    lowest_gpa = min(gpas)

    print("\nGPA Analysis:")
    print(f"Average GPA: {average_gpa:.2f}")
    print(f"Highest GPA: {highest_gpa:.2f}")
    print(f"Lowest GPA: {lowest_gpa:.2f}")

    print("\nStudents above average GPA:")
    for name, gpa in zip(students, gpas):
        if gpa > average_gpa:
            print(f"{name}: {gpa:.2f}")

    print(f"\nPredicted Scholarship Winners (GPA >= {scholarship_threshold}):")
    for name, gpa in zip(students, gpas):
        if gpa >= scholarship_threshold:
            print(f"{name} ({gpa:.2f})")


#task E
def collect_students_gpas(count: int = 25) -> Tuple[List[str], List[float]]:
    students: List[str] = []
    gpas: List[float] = []

    for i in range(count):
        print(f"\nEnter details for student {i + 1}")
        name = input("Enter student name: ").strip()
        while not name:
            name = input("Name cannot be blank. Enter student name: ").strip()

        while True:
            gpa_str = input("Enter student GPA: ").strip()
            try:
                gpa = float(gpa_str)
                if gpa < 0.0 or gpa > 4.0:
                    print("GPA must be between 0.0 and 4.0.")
                    continue
                break
            except ValueError:
                print("Invalid GPA. Please enter a numeric value (e.g., 3.25).")

        students.append(name)
        gpas.append(gpa)

    # Display stored data
    print("\nStudent GPA List:")
    for name, gpa in zip(students, gpas):
        print(f"{name}: {gpa:.2f}")

    # Basic Analysis
    analyze_summary(students, gpas, scholarship_threshold=3.5)
    return students, gpas


#task F
def read_students_file(filename: str = "students.txt") -> Tuple[List[str], List[float]]:
    students: List[str] = []
    gpas: List[float] = []

    try:
        with open(filename, "r") as file:
            for lineno, line in enumerate(file, start=1):
                line = line.strip()
                if not line:
                    continue
                parts = line.split()
                if len(parts) < 2:
                    print(f"Skipping malformed line {lineno}: '{line}'")
                    continue
                # assume last token is GPA, rest make up the name
                try:
                    gpa = float(parts[-1])
                except ValueError:
                    print(f"Skipping line with invalid GPA at {lineno}: '{line}'")
                    continue
                name = " ".join(parts[:-1])
                students.append(name)
                gpas.append(gpa)
    except FileNotFoundError:
        print(f"Error: {filename} file not found.")
        sys.exit(1)

    return students, gpas


#task G
def task_g() -> None:
    # Store student names in a list
    students = ["Jon", "Kim", "Lee", "Sara", "Miko", "Lin",
                "Toby", "Ben", "Mark", "Xia",
                "Jake", "Markus", "Teri", "Leigh"]

    # Store GPAs in a second list
    gpas = [3.25, 2.25, 2.30, 4.00, 1.90, 2.10,
            2.89, 2.75, 2.34, 3.53,
            2.75, 2.90, 3.15, 3.75]

    # Calculate average GPA
    average = sum(gpas) / len(gpas)
    print("Average GPA:", round(average, 2))
    print("\nStudents above average GPA:")
    for name, gpa in zip(students, gpas):
        if gpa > average:
            print(name, "-", gpa)

    print("\nStudents predicted to earn a scholarship (GPA >= 3.0):")
    for name, gpa in zip(students, gpas):
        if gpa >= 3.0:
            print(name, gpa, "earned a scholarship.")


#task H
def task_h() -> None:
    # List of students and their GPAs
    students = ["Jon", "Kim", "Lee", "Sara", "Miko", "Lin", "Toby", "Ben", "Mark", "Xia"]
    gpas = [3.25, 2.25, 2.30, 4.00, 1.90, 2.10, 2.89, 2.75, 2.34, 3.53]

    # Compute the average GPA
    average_gpa = sum(gpas) / len(gpas)
    print(f"The average GPA is: {average_gpa:.2f}")

    # Print students with GPA above the average
    print("\nStudents with GPA above average:")
    for name, gpa in zip(students, gpas):
        if gpa > average_gpa:
            print(name)

    # Predict which students will earn a scholarship (those with GPA >= 2.75)
    print("\nStudents who earn a scholarship:")
    for name, gpa in zip(students, gpas):
        if gpa >= 2.75:
            print(name)


#task I
def task_i() -> None:
    # Data: Student names, GPAs, and Majors
    students_data = {
        'Jon': {'GPA': 3.25, 'Major': 'Math'},
        'Kim': {'GPA': 2.25, 'Major': 'Biology'},
        'Lee': {'GPA': 2.30, 'Major': 'Math'},
        'Sara': {'GPA': 4.00, 'Major': 'Math'},
        'Miko': {'GPA': 1.90, 'Major': 'Math'},
        'Lin': {'GPA': 2.10, 'Major': 'Biology'},
        'Toby': {'GPA': 2.75, 'Major': 'Biology'}
    }

    total_gpa = sum(data['GPA'] for data in students_data.values())
    total_students = len(students_data)
    average_gpa = total_gpa / total_students
    print(f"Average GPA: {average_gpa:.2f}")

    print("\nAbove average students:")
    for student, data in students_data.items():
        if data['GPA'] > average_gpa:
            print(f"{student}: {data['GPA']}")

    print("\nScholarship predictions:")
    for student, data in students_data.items():
        if data['GPA'] > average_gpa:
            if data['Major'] == 'Math' and student not in ['Teri', 'Anders']:
                print(f"{student} earned a scholarship.")
            elif data['Major'] == 'Biology':
                print(f"{student} earned a scholarship.")
        else:
            print(f"{student} did not earn a scholarship.")


if __name__ == "__main__":
    # Run non-interactive tasks
    task_a_to_d()
    task_g()
    task_h()
    task_i()

    # To run interactive Task E uncomment below:
    # collect_students_gpas(25)

    # To run file-backed Task F uncomment below:
    # students_f, gpas_f = read_students_file("students.txt")
    # analyze_summary(students_f, gpas_f, scholarship_threshold=3.5)
