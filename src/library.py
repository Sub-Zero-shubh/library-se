class Library:
    def __init__(self):
        self.books = {}  # Dictionary to store {book_id: {"title": title, "author": author, "status": "Available"}}

    def add_book(self, book_id, title, author):
        if book_id in self.books:
            raise ValueError("Duplicate Book ID")
        self.books[book_id] = {"title": title, "author": author, "status": "Available"}
    def borrow_book(self, book_id):
        # Check if book exists and if it's already borrowed
        if book_id not in self.books:
            raise KeyError("Book ID not found")
        if self.books[book_id]["status"] == "Borrowed":
            [span_3](start_span)raise ValueError("Book is already borrowed") # Requirement: Duplicate borrow error[span_3](end_span)
        self.books[book_id]["status"] = "Borrowed"

    def return_book(self, book_id):
        if book_id in self.books:
            [span_4](start_span)self.books[book_id]["status"] = "Available" # Requirement: Update status[span_4](end_span)
