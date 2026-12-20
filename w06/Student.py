class Student:
    def __init__(self, sid, fullname, gpa, unit):
        self._sid = sid
        self._fullname = fullname
        self._gpa = gpa
        self._unit = unit

    def __str__(self):
        return f"Student : {self._sid} {self._fullname}"

    def enrollFee(self):
        return 0

    def isGraduate(self):
        return False

    @property
    def sid(self):
        return self._sid
    @sid.setter
    def sid(self, value):
        self._sid = value

    @property
    def fullname(self):
        return self._fullname
    @fullname.setter
    def fullname(self, value):
        self._fullname = value

    @property
    def gpa(self):
        return self._gpa
    @gpa.setter
    def gpa(self, value):
        self._gpa = value

    @property
    def unit(self):
        return self._unit
    @unit.setter
    def unit(self, value):
        self._unit = value