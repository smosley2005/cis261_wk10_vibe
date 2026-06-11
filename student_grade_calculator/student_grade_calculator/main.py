# main.py

def main():
    print("Welcome to the Student Grade Calculator!")
    student_records = {}

    while True:
        action = input("Choose an action: [1] Add Student, [2] View Students, [3] Exit: ")

        if action == '1':
            name = input("Enter student's name: ")
            scores = input("Enter test scores separated by commas: ")
            scores = list(map(float, scores.split(',')))
            student_records[name] = scores
            print(f"Added {name} with scores: {scores}")

        elif action == '2':
            if not student_records:
                print("No student records available.")
            else:
                print("Student Records:")
                for name, scores in student_records.items():
                    average_score = sum(scores) / len(scores)
                    print(f"{name}: Scores: {scores}, Average: {average_score:.2f}")

        elif action == '3':
            print("Exiting the program.")
            break

        else:
            print("Invalid action. Please choose again.")

if __name__ == "__main__":
    main()