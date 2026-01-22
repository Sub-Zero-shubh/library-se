import unittest
from src.library import Library

class TestLibrary(unittest.TestCase):
    # Sprint 1 Tests
    def test_add_book_success(self):
        lib = Library()
        lib.add_book("101", "Python", "Author")
        self.assertIn("101", lib.books)

    def test_add_duplicate_book_error(self):
        lib = Library()
        lib.add_book("101", "Python", "Author")
        with self.assertRaises(ValueError):
            lib.add_book("101", "Duplicate", "Author")

    # Sprint 2 Tests
    def test_borrow_available_book(self):
        lib = Library()
        lib.add_book("201", "Git", "Author")
        lib.borrow_book("201")
        self.assertEqual(lib.books["201"]["status"], "Borrowed")

    def test_borrow_unavailable_book_error(self):
        lib = Library()
        lib.add_book("201", "Git", "Author")
        lib.borrow_book("201")
        with self.assertRaises(ValueError):
            lib.borrow_book("201")

    def test_return_book_updates_status(self):
        lib = Library()
        lib.add_book("201", "Git", "Author")
        lib.borrow_book("201")
        lib.return_book("201")
        self.assertEqual(lib.books["201"]["status"], "Available")

    # Sprint 3 Tests
    def test_report_contains_header(self):
        lib = Library()
        report = lib.get_report()
        self.assertEqual(report[0], "ID | Title | Author | Status")

    def test_report_contains_entry(self):
        lib = Library()
        lib.add_book("301", "Agile", "Author")
        report = lib.get_report()
        self.assertTrue(any("301" in line for line in report))

