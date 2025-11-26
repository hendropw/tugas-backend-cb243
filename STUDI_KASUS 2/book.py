from author import Author

class Book:
    """
    Kelas Book mewakili buku dengan author.
    """
    def __init__(self, isbn, title, author):
        self.isbn = isbn
        self.title = title
        self.author = author

    def display_info(self):
        print(f"Buku: {self.title} oleh {self.author.name}")

    def calculate_late_fee(self, days_late):
        return days_late * 2000  # tarif
