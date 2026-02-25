"""Entry point to demonstrate the library system."""

from .core import Book, Library, borrow_item


def main():
    """Demonstrates the library system's features."""
    print("--- 1. Initializing Library & Books ---")
    my_library = Library()
    book1 = Book("1984", "George Orwell", 328)
    book2 = Book("Brave New World", "Aldous Huxley", 311)

    # Tests __str__ and __len__
    print(f"Book 1 Details: {book1} | Pages: {len(book1)}")

    print("\n--- 2. Access Control (Closure) ---")
    # Trying to add without Admin role (fails)
    my_library.add_book(book1, role="Guest")
    # Adding with Admin role (succeeds)
    my_library.add_book(book1, role="Admin")
    my_library.add_book(book2, role="Admin")

    print("\n--- 3. Iterating the Container ---")
    # Testing __getitem__
    for book in my_library:
        print(f"Found on shelf: {book}")

    print("\n--- 4. Logging Access (Decorators) ---")
    # Testing @track_access
    my_library.borrow_book(book1)
    my_library.return_book(book1)

    print("\n--- 5. The 'Duck' Test ---")

    class Magazine:
        """A simple class to demonstrate duck typing."""
        def __init__(self, title):
            self.title = title

    mag = Magazine("Tech Today")
    # Should work seamlessly because it has 'title'
    borrow_item(mag)


if __name__ == "__main__":
    main()
