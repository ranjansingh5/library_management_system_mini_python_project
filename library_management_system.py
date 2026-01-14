library = {}

def add_book():
    book = input("Enter book name: ")
    library[book] = library.get(book, 0) + 1
    print("📘 Book added")

def issue_book():
    book = input("Enter book name to issue: ")
    if library.get(book, 0) > 0:
        library[book] -= 1
        print("📕 Book issued")
    else:
        print("❌ Book not available")

def return_book():
    book = input("Enter book name to return: ")
    library[book] = library.get(book, 0) + 1
    print("📗 Book returned")

def view_books():
    print("\n📚 Available Books:")
    for book, qty in library.items():
        print(book, ":", qty)

while True:
    print("\n📚 Library Management System")
    print("1. Add Book")
    print("2. Issue Book")
    print("3. Return Book")
    print("4. View Books")
    print("5. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        add_book()
    elif choice == "2":
        issue_book()
    elif choice == "3":
        return_book()
    elif choice == "4":
        view_books()
    elif choice == "5":
        break
    else:
        print("❌ Invalid choice")
