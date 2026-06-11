# Samantha Adkins
# CIS261
# WK10 VIBE Coding

FILE_NAME = "student_grades.txt"

def load_records(filename):
    records = []
    try:
        with open(filename, "r") as file:
            for line in file:
                line = line.strip()
                if not line:
                    continue
                parts = line.split("|")
                if len(parts) != 7:
                    continue
                name, student_id, test1, test2, test3, average, grade = parts
                try:
                    records.append({
                        "name": name,
                        "id": student_id,
                        "test1": float(test1),
                        "test2": float(test2),
                        "test3": float(test3),
                        "average": float(average),
                        "grade": grade
                    })
                except ValueError:
                    continue
    except FileNotFoundError:
        pass
    except IOError as error:
        print(f"Error loading file: {error}")
    return records

def save_records(filename, records):
    try:
        with open(filename, "w") as file:
            for student in records:
                line = (
                    f"{student['name']}|{student['id']}|"
                    f"{student['test1']:.2f}|{student['test2']:.2f}|"
                    f"{student['test3']:.2f}|{student['average']:.2f}|"
                    f"{student['grade']}\n"
                )
                file.write(line)
        print("Student records saved to", filename)
    except IOError as error:
        print(f"Error saving file: {error}")

def calculate_average(test1, test2, test3):
    return (test1 + test2 + test3) / 3.0

def calculate_grade(average):
    if average >= 90:
        return "A"
    if average >= 80:
        return "B"
    if average >= 70:
        return "C"
    if average >= 60:
        return "D"
    return "F"

def get_input(prompt):
    value = input(prompt).strip()
    if value.upper() == "ESC" or value == "\x1b":
        return None
    return value

def get_score(prompt):
    while True:
        value = get_input(prompt)
        if value is None:
            return None
        try:
            score = float(value)
            if score < 0 or score > 100:
                print("Please enter a score between 0 and 100.")
                continue
            return score
        except ValueError:
            print("Invalid input. Enter a numeric score.")

def add_student(records):
    print("\nAdd New Student Record")
    name = get_input("Enter student name (or ESC to cancel): ")
    if name is None or name == "":
        return
    student_id = get_input("Enter student ID (or ESC to cancel): ")
    if student_id is None or student_id == "":
        return

    test1 = get_score("Enter Test 1 score (0-100): ")
    if test1 is None:
        return
    test2 = get_score("Enter Test 2 score (0-100): ")
    if test2 is None:
        return
    test3 = get_score("Enter Test 3 score (0-100): ")
    if test3 is None:
        return

    average = calculate_average(test1, test2, test3)
    grade = calculate_grade(average)

    records.append({
        "name": name,
        "id": student_id,
        "test1": test1,
        "test2": test2,
        "test3": test3,
        "average": average,
        "grade": grade
    })
    print(f"Student '{name}' added with average {average:.2f} and grade {grade}.")

def display_students(records):
    if not records:
        print("\nNo student records to display.")
        return
    print("\nStudent Records")
    header = f"{'Name':<20}{'ID':<12}{'Test1':>8}{'Test2':>8}{'Test3':>8}{'Average':>10}{'Grade':>8}"
    print(header)
    print("-" * len(header))
    for student in records:
        print(
            f"{student['name']:<20}"
            f"{student['id']:<12}"
            f"{student['test1']:>8.2f}"
            f"{student['test2']:>8.2f}"
            f"{student['test3']:>8.2f}"
            f"{student['average']:>10.2f}"
            f"{student['grade']:>8}"
        )

def class_statistics(records):
    if not records:
        print("\nNo student records available to calculate statistics.")
        return
    averages = [student["average"] for student in records]
    highest = max(averages)
    lowest = min(averages)
    class_avg = sum(averages) / len(averages)
    print("\nClass Statistics")
    print(f"Highest average: {highest:.2f}")
    print(f"Lowest average:  {lowest:.2f}")
    print(f"Class average:   {class_avg:.2f}")

def search_student(records):
    if not records:
        print("\nNo student records available to search.")
        return
    term = get_input("Enter student name to search (or ESC to cancel): ")
    if term is None or term == "":
        return
    term_lower = term.lower()
    matches = [s for s in records if term_lower in s["name"].lower()]
    if not matches:
        print(f"No records found matching '{term}'.")
        return
    print(f"\nSearch results for '{term}':")
    for student in matches:
        print(
            f"Name: {student['name']}, ID: {student['id']}, "
            f"Test1: {student['test1']:.2f}, Test2: {student['test2']:.2f}, "
            f"Test3: {student['test3']:.2f}, Average: {student['average']:.2f}, "
            f"Grade: {student['grade']}"
        )

def main():
    records = load_records(FILE_NAME)
    if records:
        print(f"Loaded {len(records)} student record(s) from {FILE_NAME}.")
    else:
        print(f"No existing records found. Starting with an empty list.")
    while True:
        print("\nStudent Grade Calculator Menu")
        print("1. Add New student")
        print("2. Display All Student records")
        print("3. View Class Statistics")
        print("4. Search for a student by name")
        print("5. Save and Exit (or press ESC)")
        choice = get_input("Select an option (1-5) or press ESC to exit: ")
        if choice is None:
            save_records(FILE_NAME, records)
            print("Exiting program.")
            break
        if choice == "1":
            add_student(records)
        elif choice == "2":
            display_students(records)
        elif choice == "3":
            class_statistics(records)
        elif choice == "4":
            search_student(records)
        elif choice == "5":
            save_records(FILE_NAME, records)
        else:
            print("Invalid selection. Enter 1-5 or ESC to exit.")

if __name__ == "__main__":
    main()
