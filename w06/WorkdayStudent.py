from Student import Student

class WorkdayStudent(Student):
    def __init__(self, sid, fullname, gpa, unit, activityHour, engScore=False, itScore=False):
        super().__init__(sid, fullname, gpa, unit)
        self._activityHour = activityHour
        self._engScore = engScore
        self._itScore = itScore

    def __str__(self):
        return f"{super().__str__()} : Activity {self._activityHour} Hour"

    def enrollFee(self):
        return 13000 * 8

    def isGraduate(self):
        return self._gpa >= 2.00 and self._activityHour >= 160 and self._engScore and self._itScore