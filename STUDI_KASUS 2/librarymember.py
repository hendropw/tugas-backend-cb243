class LibraryMember:
    """
    Member pustaka yang bisa pinjam item.
    """
    def __init__(self, member_id, name):
        self.member_id = member_id
        self.name = name
        self.borrowed_items = []

    def borrow_item(self, item):
        self.borrowed_items.append(item)
        print(f"{self.name} meminjam {item.title}")

    def return_item(self, item):
        if item in self.borrowed_items:
            self.borrowed_items.remove(item)
            print(f"{self.name} mengembalikan {item.title}")
