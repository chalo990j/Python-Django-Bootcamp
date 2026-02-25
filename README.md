# Library System

A simple Python library system demonstrating core concepts like dunder methods, closures, decorators, and more.

## Project Description

This project is a small-scale simulation of a library system. It's designed to showcase several key Python features in a practical context. The system allows for adding, borrowing, and returning books, with access control and logging functionalities.

## Setup and Usage

To get started with this project, follow these steps:

1.  **Clone the repository:**
    ```bash
    git clone <repository-url>
    ```

2.  **Navigate to the project directory:**
    ```bash
    cd library-system
    ```

3.  **Run the demonstration:**
    ```bash
    python -m library_system
    ```
    This will execute the `__main__.py` file, which demonstrates the library's features.

## MRO Analysis: C3 Linearization

Method Resolution Order (MRO) is the order in which Python searches for a method in a class hierarchy. In the case of multiple inheritance, Python uses the C3 linearization algorithm to determine the MRO.

Let's consider a hypothetical `DigitalBook` class that inherits from both our existing `Book` class and a new `Software` class:

```python
class Software:
    def __init__(self, version):
        self.version = version

    def __str__(self):
        return f"Software Version: {self.version}"

class DigitalBook(Book, Software):
    def __init__(self, title, author, pages, version):
        Book.__init__(self, title, author, pages)
        Software.__init__(self, version)
```

The MRO for the `DigitalBook` class would be calculated as follows:

`MRO(DigitalBook) = [DigitalBook] + merge(MRO(Book), MRO(Software), [Book, Software])`

1.  `MRO(Book) = [Book, object]`
2.  `MRO(Software) = [Software, object]`
3.  `merge` operation:
    *   The merge looks at the heads of the lists. `Book` is a good head, so we add it to the MRO.
    *   The MRO is now `[DigitalBook, Book]`.
    *   We remove `Book` from the lists to be merged.
    *   The next head is `Software`, so we add it.
    *   The MRO is now `[DigitalBook, Book, Software]`.
    *   The final remaining class is `object`.

The final MRO for `DigitalBook` would be: `[DigitalBook, Book, Software, object]`

This means if you call a method on a `DigitalBook` object, Python will look for it in `DigitalBook` first, then in `Book`, then in `Software`, and finally in the base `object` class.

## Duck Typing in `borrow_item`

The `borrow_item` function in `core.py` is a perfect example of Python's "duck typing" philosophy.

```python
def borrow_item(item):
    """Demonstrates Duck Typing by checking for a 'title' attribute."""
    if hasattr(item, 'title'):
        print(f"Duck Typing Success: Borrowed item with title '{item.title}'.")
    else:
        print("Duck Typing Error: Item does not have a 'title' attribute.")
```

Instead of checking if the `item` is a `Book` or a `Magazine`, the function only cares if the `item` has a `title` attribute. If it has a `title` (if it "quacks like a duck"), the function will treat it as a borrowable item.

This approach makes the function more flexible and reusable. You can pass any object to `borrow_item`, and as long as it has a `title` attribute, it will work.
