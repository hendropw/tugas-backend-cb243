class Person:
    """
    Kelas Person mewakili sebuah individu dengan atribut dasar.
    """
    def __init__(self, name, phoneNumber, emailAddress):
        self.name = name
        self.phoneNumber = phoneNumber
        self.emailAddress = emailAddress
        self.address = None
    
    def purchaseParkingPass(self):
        """
        Fungsi pembelian pass parkir.
        """
        print(f"{self.name} melakukan pembelian pass parkir.")

    def setAddress(self, address):
        self.address = address
