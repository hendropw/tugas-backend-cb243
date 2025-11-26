class LibraryItem:
    """
    Item pustaka generik.
    """
    def __init__(self, item_id, title):
        self.item_id = item_id
        self.title = title

    def display_info(self):
        print(f"Item: {self.title}")

    def calculate_late_fee(self, days_late):
        return days_late * 1000
