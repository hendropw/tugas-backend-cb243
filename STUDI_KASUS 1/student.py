from person import Person

class Student(Person):
    """
    Kelas Student adalah turunan Person, menambah studentNumber dan averageMark.
    """
    def __init__(self, name, phoneNumber, emailAddress, studentNumber, averageMark):
        super().__init__(name, phoneNumber, emailAddress)
        self.studentNumber = studentNumber
        self.averageMark = averageMark
        self.supervisor = None

    def isEligibleToEnroll(self, course):
        return self.averageMark > 60  # contoh syarat

    def getSeminarsTaken(self):
        return 3  # dummy
