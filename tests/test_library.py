import unittest
from src.library import Library

class TestLibrary(unittest.TestCase):
    def test_add_book_success(self):
        lib = Library()
        lib.add_book("101", "Python Basics", "John Doe")
        self.assertIn("101", lib.books)

    def test_add_duplicate_book(self):
        lib = Library()
        lib.add_book("101", "Python Basics", "John Doe")
        with self.assertRaises(ValueError):
            lib.add_book("101", "Another Title", "Jane Doe")
