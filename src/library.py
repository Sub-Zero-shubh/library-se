class Library:
    def __init__(self):
        self.books = {}  # Dictionary to store {book_id: {"title": title, "author": author, "status": "Available"}}

    def add_book(self, book_id, title, author):
        if book_id in self.books:
            raise ValueError("Duplicate Book ID")
        self.books[book_id] = {"title": title, "author": author, "status": "Available"}
