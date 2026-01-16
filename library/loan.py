from datetime import datetime

class Loan:
    """Represents a loan of a book to a member."""

    def __init__(self, book, member):
        self.book = book
        self.member = member
        self.date = datetime.now().strftime("%Y-%m-%d")

    def to_dict(self):
        return {"book_id": self.book._id, "member_id": self.member._member_id, "date": self.date}

    def __str__(self):
        return f"{self.member._name} borrowed {self.book._title} on {self.date}"
