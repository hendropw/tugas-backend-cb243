class Address:
    """
    Menyimpan data alamat.
    """
    def __init__(self, street, city, state, postalCode, country):
        self.street = street
        self.city = city
        self.state = state
        self.postalCode = postalCode
        self.country = country

    def validate(self):
        # Validasi sederhana
        return bool(self.street and self.city and self.postalCode)

    def outputAsLabel(self):
        return f"{self.street}, {self.city}, {self.state}, {self.postalCode}, {self.country}"
