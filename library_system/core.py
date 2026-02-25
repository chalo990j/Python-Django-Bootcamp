"""Core classes for the library system."""

from .utils import track_access, permission_check


class Book:
    """Represents a book in the library."""
    def __init__(self, title: str, author: str, pages: int):
        self.title = title
        self.author = author
        self.pages = pages

    def __str__(self):
        """User-friendly print representation."""
        return f"{self.title} by {self.author}"

    def __len__(self):
        """Returns the number of pages in the book."""
        return self.pages

    def __eq__(self, other):
        """Compares two Book objects by title and author."""
        if isinstance(other, Book):
            return self.title == other.title and self.author == other.author
        return False


class Library:
    """A container for Book objects."""
    def __init__(self):
        self._books = []

    def __getitem__(self, index):
        """Makes the library iterable using a for loop."""
        return self._books[index]

    def __len__(self):
        """Returns the total number of books."""
        return len(self._books)

    @permission_check(required_role="Admin")
    def add_book(self, book: Book, *, role: str = "Guest"):
        """Adds a book to the library, restricted to Admin."""
        self._books.append(book)
        print(f"Success: Added '{book}' to the library.")

    @track_access
    def borrow_book(self, book: Book):
        """Removes a book from the library to simulate borrowing."""
        if book in self._books:
            self._books.remove(book)
            print(f"Action: Borrowed '{book}'.")
        else:
            print("Action Failed: Book not found in library.")

    @track_access
    def return_book(self, book: Book):
        """Adds a book back to the library."""
        self._books.append(book)
        print(f"Action: Returned '{book}'.")


def borrow_item(item):
    """Demonstrates Duck Typing by checking for a 'title' attribute."""
    if hasattr(item, 'title'):
        print(f"Duck Typing Success: Borrowed item with title '{item.title}'.")
    else:
        print("Duck Typing Error: Item does not have a 'title' attribute.")
