from Student import Student

class WeekendStudent(Student):
    def __init__(self, sid, fullname, gpa, unit):
        super().__init__(sid, fullname, gpa, unit)

    def enrollFee(self):
        return self._unit * 600

    def isGraduate(self):
        return self._gpa >= 2.00