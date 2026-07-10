import json
import os
from .library import Library, Book

STORAGE_FILE = "library_data.json"

def save_library(library: Library, filename: str = STORAGE_FILE):
    """Saves the library state to a JSON file."""
    data = [book.to_dict() for book in library.get_all_books()]
    with open(filename, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4)

def load_library(filename: str = STORAGE_FILE) -> Library:
    """Loads library state from a JSON file, or returns a fresh Library."""
    library = Library()
    if not os.path.exists(filename):
        return library
        
    with open(filename, "r", encoding="utf-8") as f:
        try:
            data = json.load(f)
            for item in data:
                book = Book(**item)
                library.add_book(book)
        except (json.JSONDecodeError, ValueError):
            print("Warning: Storage file corrupted. Starting with an empty library.")
    return library