import unittest


class Student:

    def __init__(self, student_id, name, gpa):
        self.student_id = student_id
        self.name = name
        self.gpa = gpa


class TestStudent(unittest.TestCase):

    def test_student_creation_and_gpa(self):
        student = Student(student_id="20232020", name="Atakan Toksöz", gpa=3.12)

        self.assertEqual(student.student_id, "20232020")
        self.assertEqual(student.name, "Atakan Toksöz")
        self.assertAlmostEqual(student.gpa, 3.12)


if __name__ == "__main__":
    unittest.main()
