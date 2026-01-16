class Member:
    """Library member."""

    def __init__(self, member_id, name):
        self._member_id = member_id
        self._name = name
        self._borrowed_books = []

    def borrow_book(self, book):
        if book in self._borrowed_books:
            raise Exception("Already borrowed")
        book.borrow()
        self._borrowed_books.append(book)

    def return_book(self, book):
        if book not in self._borrowed_books:
            raise Exception("Book not borrowed")
        book.return_book()
        self._borrowed_books.remove(book)

    def to_dict(self):
        return {"member_id": self._member_id, "name": self._name, "borrowed_books": [b._id for b in self._borrowed_books]}

    def __str__(self):
        return f"{self._name} (ID:{self._member_id})"
