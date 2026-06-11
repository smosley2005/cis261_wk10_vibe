def format_score(score):
    """Format the score to two decimal places."""
    return f"{score:.2f}"

def display_student_info(students):
    """Display student information in a formatted table."""
    print(f"{'Name':<20}{'Average Score':<15}{'Letter Grade':<15}")
    print("-" * 50)
    for student in students:
        name = student['name']
        average_score = format_score(student['average_score'])
        letter_grade = student['letter_grade']
        print(f"{name:<20}{average_score:<15}{letter_grade:<15}")

def calculate_class_statistics(students):
    """Calculate and return class statistics."""
    if not students:
        return None, None, None

    total_scores = sum(student['average_score'] for student in students)
    average_class_score = total_scores / len(students)
    highest_score = max(student['average_score'] for student in students)
    lowest_score = min(student['average_score'] for student in students)

    return format_score(average_class_score), highest_score, lowest_score