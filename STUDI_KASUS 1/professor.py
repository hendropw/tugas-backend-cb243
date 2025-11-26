from person import Person

class Professor(Person):
    """
    Kelas Profesor dengan atribut tambahan dan relasi supervisi.
    """
    def __init__(self, name, phoneNumber, emailAddress, salary, staffNumber, yearsOfService, numberOfClasses):
        super().__init__(name, phoneNumber, emailAddress)
        self.salary = salary
        self._staffNumber = staffNumber
        self.__yearsOfService = yearsOfService
        self.numberOfClasses = numberOfClasses
        self.students_supervised = []

    def supervise(self, student):
        self.students_supervised.append(student)
        student.supervisor = self
