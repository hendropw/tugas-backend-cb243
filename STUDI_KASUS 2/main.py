from author import Author
from book import Book
from librarymember import LibraryMember

if __name__ == "__main__":
    penulis = Author("Tere Liye", 1979)
    buku = Book("123456789", "Selamatkan Hatimu", penulis)
    member = LibraryMember(101, "Sari")
    member.borrow_item(buku)
    buku.display_info()
    print(f"Denda: {buku.calculate_late_fee(3)}")
    member.return_item(buku)
