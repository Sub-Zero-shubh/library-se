class Library:
    def __init__(self):
        # Requirement: In-memory data structure (no database)
        self.books = {}

    def add_book(self, book_id, title, author):
        # Requirement: Reject duplicate IDs
        if book_id in self.books:
            raise ValueError("Duplicate Book ID")
        self.books[book_id] = {
            "title": title,
            "author": author,
            "status": "Available"
        }

    def borrow_book(self, book_id):
        # Requirement: Raise error if already borrowed
        if self.books[book_id]["status"] == "Borrowed":
            raise ValueError("Book is already borrowed")
        self.books[book_id]["status"] = "Borrowed"

    def return_book(self, book_id):
        # Requirement: Update status correctly
        if book_id in self.books:
            self.books[book_id]["status"] = "Available"

    def get_report(self):
        # Requirement: Report contains header and book details
        report = ["ID | Title | Author | Status"]
        for b_id, info in self.books.items():
            line = f"{b_id} | {info['title']} | {info['author']} | {info['status']}"
            report.append(line)
        return report

