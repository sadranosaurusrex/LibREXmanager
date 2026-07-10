class Book:
    def __init__(
        self, 
        title: str, 
        author: str, 
        genre: str, 
        shelf: str, 
        row: int, 
        column: int, 
        rate: int = 0, 
        address: str | None = None
    ):
        self.title = title
        self.author = author
        self.genre = genre
        self.shelf = shelf
        self.row = row 
        self.column = column
        self.rate = max(0, min(rate, 5))
        self._custom_address = address

    @property
    def address(self) -> str:
        if self._custom_address is not None:
            return self._custom_address
        return f"{self.shelf}, {self.row}, {self.column}"

    def to_dict(self) -> dict:
        """Converts object data to a dictionary for easy JSON saving."""
        return {
            "title": self.title, "author": self.author, "genre": self.genre,
            "shelf": self.shelf, "row": self.row, "column": self.column,
            "rate": self.rate, "address": self._custom_address
        }

    def __repr__(self) -> str:
        return f"Book(title='{self.title}', author='{self.author}')"


class Library: 
    def __init__(self):
        self.books: dict[str, Book] = {}

    def add_book(self, book: Book):
        if book.title in self.books:
            raise ValueError(f"A book with the title '{book.title}' already exists.")
        self.books[book.title] = book

    def remove_book(self, title: str):
        if title not in self.books:
            raise KeyError(f"Book titled '{title}' not found in library.")
        del self.books[title]

    def get_all_books(self) -> list[Book]:
        return list(self.books.values())