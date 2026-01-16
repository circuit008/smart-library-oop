from abc import ABC, abstractmethod

class Book(ABC):
    """Abstract class for all books."""

    def __init__(self, _id, _title, _author):
        self._id = _id
        self._title = _title
        self._author = _author

    @abstractmethod
    def borrow(self):
        pass

    @abstractmethod
    def return_book(self):
        pass

    @abstractmethod
    def to_dict(self):
        pass

    def __str__(self):
        return f"{self._title} by {self._author} (ID:{self._id})"

    def __eq__(self, other):
        return isinstance(other, Book) and self._id == other._id

class PhysicalBook(Book):
    """Physical book with available copies."""
    def __init__(self, _id, _title, _author, copies):
        super().__init__(_id, _title, _author)
        self._copies = copies

    def borrow(self):
        if self._copies <= 0:
            raise Exception("Book not available")
        self._copies -= 1

    def return_book(self):
        self._copies += 1

    def to_dict(self):
        return {"type":"PhysicalBook","id":self._id,"title":self._title,"author":self._author,"copies":self._copies}

class EBook(Book):
    """EBook (always available)."""
    def __init__(self, _id, _title, _author, file_size_mb):
        super().__init__(_id, _title, _author)
        self._file_size_mb = file_size_mb

    def borrow(self): pass
    def return_book(self): pass
    def to_dict(self):
        return {"type":"EBook","id":self._id,"title":self._title,"author":self._author,"file_size_mb":self._file_size_mb}
