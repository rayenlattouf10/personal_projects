#     LIBRARY MANAGEMENT

import json

books = []


# Load books from JSON
def load_books():
    global books

    try:
        with open("library.json", "r") as file:
            books = json.load(file)

    except FileNotFoundError:
        books = []
        print("No library data found.")


# Save books to JSON
def save_books():
    with open("library.json", "w") as file:
        json.dump(books, file, indent=4)


# View all books
def view_books():
    if len(books) == 0:
        print("No books available.")
        return

    print("\n====== BOOK LIST ======")

    for book in books:
        status = "Available" if book["available"] else "Borrowed"

        print(
            f"ID: {book['id']} | "
            f"Title: {book['title']} | "
            f"Author: {book['author']} | "
            f"Status: {status}"
        )


# Add a book
def add_book():
    title = input("Enter book title: ")
    author = input("Enter author: ")

    book = {
        "id": len(books) + 1,
        "title": title,
        "author": author,
        "available": True
    }

    books.append(book)
    save_books()

    print("Book added successfully!")


# Search books
def search_book():
    keyword = input("Enter title or author to search: ").lower()

    found = False

    for book in books:
        if keyword in book["title"].lower() or keyword in book["author"].lower():

            status = "Available" if book["available"] else "Borrowed"

            print(
                f"\n{book['title']} by {book['author']} - {status}"
            )

            found = True

    if not found:
        print("No books found.")


# Borrow book
def borrow_book():
    try:
        book_id = int(input("Enter book ID: "))

        for book in books:
            if book["id"] == book_id:

                if book["available"]:
                    book["available"] = False
                    save_books()
                    print("Book borrowed successfully!")
                else:
                    print("Book is already borrowed.")

                return

        print("Book not found.")

    except ValueError:
        print("Invalid ID.")


# Return book
def return_book():
    try:
        book_id = int(input("Enter book ID: "))

        for book in books:
            if book["id"] == book_id:

                if not book["available"]:
                    book["available"] = True
                    save_books()
                    print("Book returned successfully!")
                else:
                    print("Book was not borrowed.")

                return

        print("Book not found.")

    except ValueError:
        print("Invalid ID.")


# Main Menu
def main():

    load_books()

    while True:

        print("\n==============================")
        print("     LIBRARY MANAGEMENT")
        print("==============================")
        print("1. View Books")
        print("2. Add Book")
        print("3. Search Book")
        print("4. Borrow Book")
        print("5. Return Book")
        print("6. Exit")

        choice = input("Choose option: ")

        if choice == "1":
            view_books()

        elif choice == "2":
            add_book()

        elif choice == "3":
            search_book()

        elif choice == "4":
            borrow_book()

        elif choice == "5":
            return_book()

        elif choice == "6":
            save_books()
            print("Goodbye!")
            break

        else:
            print("Invalid choice.")


main()