class StudentModel:
    """Stores student data in memory."""

    def __init__(self):
        self._next_id = 1
        self._students = []
        self.add_student("Asha", "Computer Science")
        self.add_student("Bikash", "Mathematics")
        self.add_student("Sita", "Physics")

    def get_students(self):
        return [student.copy() for student in self._students]

    def add_student(self, name, subject):
        cleaned_name = name.strip()
        cleaned_subject = subject.strip()
        if not cleaned_name or not cleaned_subject:
            return None

        student = {
            "id": self._next_id,
            "name": cleaned_name,
            "subject": cleaned_subject,
        }
        self._students.append(student)
        self._next_id += 1
        return student.copy()

    def edit_student(self, student_id, name, subject):
        cleaned_name = name.strip()
        cleaned_subject = subject.strip()
        if not cleaned_name or not cleaned_subject:
            return None

        student = self._find_student(student_id)
        if student is None:
            return False

        student["name"] = cleaned_name
        student["subject"] = cleaned_subject
        return student.copy()

    def delete_student(self, student_id):
        student = self._find_student(student_id)
        if student is None:
            return False

        self._students.remove(student)
        return True

    def _find_student(self, student_id):
        for student in self._students:
            if student["id"] == student_id:
                return student
        return None
