print("=" * 30)
print("Welcome to the Openshelf!")
print("=" * 30)
print("A community where books find their new readers")
print("Give a book. Find a book. Share the joy of reading!")
print("Join our community and explore a world of stories.")
books = []
while True:
    print("\n--- MAIN MENU ---")
    print("1. Add a Book")
    print("2. Browse Available Books")
    print("3. Borrow a Book")
    print("4. Return a Book")
    print("5. Exit")
    choice = input("Enter your choice (1-5): ")
    if choice == "1":
        donor=input("Enter your name: ")
        book_title = input("Enter the title of the book: ")
        book_author = input("Enter the author of the book: ")
        print(f"Thank you, {donor}, for donating '{book_title}' by {book_author}!")
        while True:
            print("Do you want to add another book? (yes/no):")
            if input().lower() == "yes":
                book_title = input("Enter the title of the book: ")
                book_author = input("Enter the author of the book: ")
                print(f"Thank you, {donor}, for donating '{book_title}' by {book_author}!")
            else:
                break
    elif choice == "2":
        if not books:
            print("No books available at the moment. Please check back later.")
        else:
            print("\nAvailable Books:")
            for book in books:
                print(f"Title: {book['title']}, Author: {book['author']}")
    elif choice == "3":
        if not books:
            print("No books available to borrow at the moment. Please check back later.")
        else:
            book_title = input("Enter the title of the book you want to borrow: ")
            for book in books:
                if book['title'].lower() == book_title.lower():
                    print(f"You have borrowed '{book['title']}' by {book['author']}. Enjoy reading!")
                    books.remove(book)
                    break
            else:
                print(f"Sorry, '{book_title}' is not available for borrowing.")
    elif choice == "4":
        book_title = input("Enter the title of the book you want to return: ")
        book_author = input("Enter the author of the book: ")
        books.append({"title": book_title, "author": book_author})
        print(f"Thank you for returning '{book_title}' by {book_author}!")
    elif choice == "5":
        print("Thank you for using Openshelf! Goodbye!")
        break
    else:
        print("the choice you entered is invalid. Please enter a number between 1 and 5.")
