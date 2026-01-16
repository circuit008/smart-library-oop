import json
from library.book import PhysicalBook, EBook
from library.member import Member
from library.loan import Loan

class Library:
    """System controller for managing books, members, and loans."""

    def __init__(self):
        self.books = {}     # id -> Book
        self.members = {}   # id -> Member
        self.loans = []     # list of Loan

    def add_book(self, book):
        self.books[book._id] = book

    def add_member(self, member):
        self.members[member._member_id] = member

    def borrow_book(self, member_id, book_id):
        if member_id not in self.members:
            raise Exception("Member not found")
        if book_id not in self.books:
            raise Exception("Book not found")
        member = self.members[member_id]
        book = self.books[book_id]
        member.borrow_book(book)
        self.loans.append(Loan(book, member))

    def return_book(self, member_id, book_id):
        member = self.members.get(member_id)
        book = self.books.get(book_id)
        if not member or not book:
            raise Exception("Member or Book not found")
        member.return_book(book)
        self.loans = [l for l in self.loans if not (l.book==book and l.member==member)]

    def save_to_file(self, filename):
        data = {
            "books": [b.to_dict() for b in self.books.values()],
            "members": [m.to_dict() for m in self.members.values()],
            "loans": [l.to_dict() for l in self.loans]
        }
        with open(filename, "w") as f:
            json.dump(data, f, indent=4)

    def load_from_file(self, filename):
        with open(filename, "r") as f:
            data = json.load(f)
        self.books.clear()
        self.members.clear()
        self.loans.clear()
        for b in data.get("books", []):
            if b["type"] == "PhysicalBook":
                self.add_book(PhysicalBook(b["id"], b["title"], b["author"], b["copies"]))
            else:
                self.add_book(EBook(b["id"], b["title"], b["author"], b["file_size_mb"]))
        for m in data.get("members", []):
            self.add_member(Member(m["member_id"], m["name"]))
