books = []

def add_book():
    id = input("Enter Book ID: ")
    name = input("Enter Book Name: ")
    author = input("Enter Author Name: ")

    books.append({
        "id": id,
        "name": name,
        "author": author
    })

    print("Book Added Successfully")


def view_books():
    if books == []:
        print("No Books Found")
    else:
        print("\nBooks List")
        for i in books:
            print("Book ID:", i["id"])
            print("Book Name:", i["name"])
            print("Author:", i["author"])
            print("-----------------")


def update_book():
    id = input("Enter Book ID to Update: ")

    found = False

    for i in books:
        if i["id"] == id:
            i["name"] = input("Enter New Book Name: ")
            i["author"] = input("Enter New Author Name: ")
            print("Book Updated Successfully")
            found = True
            break

    if found == False:
        print("Book Not Found")


def delete_book():
    id = input("Enter Book ID to Delete: ")

    found = False

    for i in books:
        if i["id"] == id:
            books.remove(i)
            print("Book Deleted Successfully")
            found = True
            break

    if found == False:
        print("Book Not Found")


while True:
    print("\nLibrary Management System")
    print("1. Add Book")
    print("2. View Books")
    print("3. Update Book")
    print("4. Delete Book")
    print("5. Exit")

    choice = input("Enter Choice: ")

    if choice == "1":
        add_book()

    elif choice == "2":
        view_books()

    elif choice == "3":
        update_book()

    elif choice == "4":
        delete_book()

    elif choice == "5":
        print("Thank You")
        break

    else:
        print("Wrong Choice")