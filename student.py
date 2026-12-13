class Student:
    """ A student record. """

    def __init__(self, name: str, gpa: float, sid: int) -> None:
        self.name = name
        self.CGPA = gpa
        self.ID = sid

def find_student(students: list[Student], name: str) -> bool:
    """ Return True when there is a Student in students
        which has student.name == name. """
    
    for student in students:
        if student.name == name:
            return True
    return False
    
w = Student('Pro Gamr', 2.4, 5678)
x = Student('Max Loot', 3.9, 1234)
y = Student('Law Zing', 2.9, 2468)
z = Student('Ash Born', 3.5, 3579)
l = [w, x, y, z]
print(find_student(l, 'Misty Carp'))
print(find_student(l, 'Max Loot'))

class Course:
    def __init__(self) -> None:
        self._classlist = []
        self._grades = {}

    def add_student(self, student: Student) -> None:
        if student not in self._classlist:
            self._classlist.append(student)

    def remove_student(self, student_id: int) -> None:
        self._classlist = [
            s for s in self._classlist if s.id != student_id
        ]

    def add_grade(self, name: str, marks: dict[Student, int]) -> None:
        if name not in self._grades:
            self._grades[name] = {}
        for student, mark in marks.items():
            self._grades[name][student] = mark