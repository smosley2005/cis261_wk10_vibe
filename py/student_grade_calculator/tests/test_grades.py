import unittest
from student_grade_calculator.grades import calculate_average, determine_letter_grade

class TestGrades(unittest.TestCase):

    def test_calculate_average(self):
        self.assertAlmostEqual(calculate_average([90, 80, 70]), 80.0)
        self.assertAlmostEqual(calculate_average([100, 90, 95]), 95.0)
        self.assertAlmostEqual(calculate_average([0, 0, 0]), 0.0)
        self.assertAlmostEqual(calculate_average([50]), 50.0)

    def test_determine_letter_grade(self):
        self.assertEqual(determine_letter_grade(95), 'A')
        self.assertEqual(determine_letter_grade(85), 'B')
        self.assertEqual(determine_letter_grade(75), 'C')
        self.assertEqual(determine_letter_grade(65), 'D')
        self.assertEqual(determine_letter_grade(55), 'F')

if __name__ == '__main__':
    unittest.main()