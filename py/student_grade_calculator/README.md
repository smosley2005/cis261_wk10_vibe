# Student Grade Calculator

This project is a Student Grade Calculator that manages student records, including test scores and grade calculations. It allows users to input student data, calculate average scores, and determine letter grades based on those scores.

## Project Structure

```
student_grade_calculator/
├── student_grade_calculator/
│   ├── __init__.py
│   ├── main.py
│   ├── grades.py
│   ├── records.py
│   └── utils.py
├── tests/
│   ├── __init__.py
│   ├── test_grades.py
│   └── test_records.py
├── README.md
├── requirements.txt
└── pyproject.toml
```

## Files Overview

- **`__init__.py`**: Marks the directory as a Python package. Can be left empty or used to initialize package-level variables.
  
- **`main.py`**: Entry point of the program. Handles user interaction, prompts for student data, and manages the main program flow.

- **`grades.py`**: Contains functions for calculating the average score and determining the letter grade based on the average score.

- **`records.py`**: Manages student records, including adding new records, saving to and loading from the "student_grades.txt" file, and searching for students by name.

- **`utils.py`**: Includes utility functions for formatting scores, displaying student information in a formatted table, and calculating class statistics.

- **`tests/`**: Contains unit tests for the functions in `grades.py` and `records.py`, ensuring that the calculations and record management work correctly.

## How to Run

1. Clone the repository:
   ```
   git clone <repository-url>
   cd student_grade_calculator
   ```

2. Install the required dependencies:
   ```
   pip install -r requirements.txt
   ```

3. Run the program:
   ```
   python -m student_grade_calculator.main
   ```

## Dependencies

List of dependencies required for the project will be specified in `requirements.txt`.

## License

This project is licensed under the MIT License - see the LICENSE file for details.