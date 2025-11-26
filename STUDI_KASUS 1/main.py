from address import Address
from student import Student
from professor import Professor

if __name__ == "__main__":
    addr = Address("Jl. Mawar", "Denpasar", "Bali", 80232, "Indonesia")
    prof = Professor("Dr. A", "081234", "a@univ.ac.id", 10000000, 12345, 10, 5)
    stu = Student("Budi", "082345", "budi@univ.ac.id", 222, 85)
    stu.setAddress(addr)
    prof.supervise(stu)

    print(stu.name, stu.isEligibleToEnroll("Matematika"))
    print(addr.outputAsLabel())
    prof.purchaseParkingPass()
