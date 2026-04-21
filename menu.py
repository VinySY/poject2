from addbook import add_book
from showbooks import show_books
from issuebooks import issue_book
from returnbook import return_book
def menu():
    while True:
        print("\nLibrary Management System")
        print("1. Add Book")
        print("2. Show Books")
        print("3. Issue Book")
        print("4. Return Book")  
        print("5. Exit")  
        choice = int(input("Enter your choice (1-5): "))
        if choice == 1:
            add_book()
        if choice == 2:
            show_books()
        if choice == 3:
            issue_book()
        if choice == 4:
            return_book()
        if choice == 5:
            print("Thank you for using the Library Management System! ")
            break
if __name__ == "__main__":
    menu()