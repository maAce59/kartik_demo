import json
import os

from datetime import date

FILENAME = 'books.json'

def load_books():
    if not os.path.exists(FILENAME) or os.path.getsize(FILENAME) == 0:
        return []
    with open(FILENAME, 'r', encoding= 'utf-8') as f:
        return json.load(f)

def display_books(books):
    if not books:
        print("No books to display")
        return
        
    print("-" * 40)
    for book in books:
        print(f"Title: {book["title"]} --- Rating: {book["rating"]}")
    print("-" * 40)

def search_book(books):
    term = input("Enter book title or author or tag ").strip().lower()
    search_result = [   book
        for book in books
        if term in book['title'].lower() or term in book['author'].lower() or any( term in tag.lower() for tag in book['tags'])
    ]

    if not search_result:
        print("No matches")
        return

    print(f"Matches: {len(search_result)}")
    for matching_book in search_result:
        print(f"Title: {matching_book['title']}  ------- author: {matching_book['author']} ------- rating: {matching_book['rating']}")


def add_books(books):
    book_title = input("Book title: ").strip().lower()
    book_author = input("Book author: ").strip().lower()
    if any(
        book_title.lower() == book['title'].lower() and book_author.lower() == book['author'].lower()
        for book in books
        ):
        print("Book already exists.")
        return
    while True:
        completed_date = input("When did you complete reading (YYYY-MM-DD: )").strip()
        try:
            completed_date = date.fromisoformat(completed_date).isoformat()
            break
        except ValueError:
            print("Invalide date. Try again")
    book_rating = float(input("Rating (0-10): "))
    book_category = input("Book category: ").strip().lower()
    book_tags = [ entry.strip() for entry in input("Enter tags separated by commas: ").split(',') if entry.strip() ]

    books.append({
        "title": book_title,
        "author": book_author,
        "completed": completed_date,
        "rating": book_rating,
        "category": book_category,
        "tags": book_tags
    })

    save_books(books)
    print("book added ✅")


def save_books(books):
    with open(FILENAME, 'w', encoding='utf-8') as f:
        json.dump(books, f,indent=2)

        


def run_book_db():
    books = load_books()
    while True:
        print("\n MyBooksDB")
        print("1. Add book")
        print("2. View all books")
        print("3. Search book")
        print("4. Exit")

        choice = input("Choose an option (1-4) ").strip()
        match choice:
            case "1":
                add_books(books)
            case "2":
                display_books(books)
            case "3":
                search_book(books)
            case "4":
                break
            case _:
                print("Enter valid choice")

run_book_db()
