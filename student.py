from datetime import datetime, date

class Student:
    def __init__(self, last_name, first_name, course, student_id, birth_date):
        self.last_name = str(last_name)
        self.first_name = str(first_name)
        self.course = int(course)
        self.student_id = int(student_id)
        self.birth_date = birth_date if isinstance(birth_date, date) else datetime.strptime(birth_date, "%Y-%m-%d").date()
    def birth_month(self):
        return self.birth_date.month
    def born_in_summer(self):
        return self.birth_month() in (6, 7, 8)
    def as_row(self):
        return [self.student_id, self.last_name, self.first_name, self.course, self.birth_date.isoformat()]
    def __str__(self):
        return f"{self.student_id} | {self.last_name} | {self.first_name} | {self.course} | {self.birth_date.isoformat()}"