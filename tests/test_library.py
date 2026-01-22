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
    def test_borrow_available_book(self):
        lib = Library()
        lib.add_book("101", "Python", "Author")
        lib.borrow_book("101")
        [span_5](start_span)self.assertEqual(lib.books["101"]["status"], "Borrowed") # Requirement[span_5](end_span)

    def test_borrow_unavailable_book_error(self):
        lib = Library()
        lib.add_book("101", "Python", "Author")
        lib.borrow_book("101")
        [span_6](start_span)with self.assertRaises(ValueError): # Requirement[span_6](end_span)
            lib.borrow_book("101")

    def test_return_book_updates_status(self):
        lib = Library()
        lib.add_book("101", "Python", "Author")
        lib.borrow_book("101")
        lib.return_book("101")
        [span_7](start_span)self.assertEqual(lib.books["101"]["status"], "Available") # Requirement[span_7](end_span)
