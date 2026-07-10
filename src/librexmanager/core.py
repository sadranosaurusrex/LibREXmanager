import sys
from librexmanager.library import Book
from librexmanager.utils import load_library, save_library

def main():
    library = load_library()
    print("--- Welcome to LibrexManager ---")
    
    while True:
        print("\n1. List Books\n2. Add Book\n3. Remove Book\n4. Exit")
        choice = input("Select an option: ").strip()
        
        if choice == "1":
            books = library.get_all_books()
            if not books:
                print("The library is currently empty.")
            for b in books:
                print(f"- {b.title} by {b.author} [Location: {b.address}] (Rating: {b.rate}/5)")
                
        elif choice == "2":
            try:
                title = input("Title: ")
                author = input("Author: ")
                genre = input("Genre: ")
                shelf = input("Shelf: ")
                row = int(input("Row (number): "))
                column = int(input("Column (number): "))
                rate = int(input("Rating (0-5): "))
                
                new_book = Book(title, author, genre, shelf, row, column, rate)
                library.add_book(new_book)
                save_library(library)
                print(f"Success: '{title}' added and saved!")
            except ValueError as e:
                print(f"Error: Invalid input. {e}")
                
        elif choice == "3":
            title = input("Enter the title of the book to remove: ")
            try:
                library.remove_book(title)
                save_library(library)
                print(f"Success: '{title}' removed.")
            except KeyError as e:
                print(e)
                
        elif choice == "4":
            print("Goodbye!")
            sys.exit()
        else:
            print("Invalid option. Please try again.")

if __name__ == "__main__":
    main()