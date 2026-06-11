import unittest
from student_grade_calculator.records import StudentRecords

class TestStudentRecords(unittest.TestCase):

    def setUp(self):
        self.records = StudentRecords()
        self.test_student = {
            'name': 'John Doe',
            'scores': [85, 90, 78]
        }
        self.records.add_record(self.test_student)

    def test_add_record(self):
        self.assertEqual(len(self.records.get_all_records()), 1)
        self.assertEqual(self.records.get_all_records()[0]['name'], 'John Doe')

    def test_save_load_records(self):
        self.records.save_to_file('test_student_grades.txt')
        new_records = StudentRecords()
        new_records.load_from_file('test_student_grades.txt')
        self.assertEqual(len(new_records.get_all_records()), 1)
        self.assertEqual(new_records.get_all_records()[0]['name'], 'John Doe')

    def test_search_student(self):
        found_student = self.records.search_by_name('John Doe')
        self.assertIsNotNone(found_student)
        self.assertEqual(found_student['name'], 'John Doe')

    def tearDown(self):
        import os
        if os.path.exists('test_student_grades.txt'):
            os.remove('test_student_grades.txt')

if __name__ == '__main__':
    unittest.main()