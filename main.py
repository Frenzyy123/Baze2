from models.db import connection
from models.book import *
from models.users import *




while True:
    print("1. Insert a random book")
    print("2. Display all books")
    print("3. Show book by ID")
    print("4. Delete a book by ID")
    print("0. Exit")
    x = int(input("Choose an action :"))
    if x == 1:
        gen = generate_book_genre()
        author_name = generate_author_name()
        book_title = generate_book_title()
        date_of_birth = generate_dob()
        user = insert_user(connection,date_of_birth,author_name)
        insert_book(connection,book_title,gen,user)
    elif x == 2:
        books = get_all_books(connection)
        print(books)
    elif x == 3:
        book_id = int(input("Type in ID :"))
        book = get_book(connection,book_id)
        if book:
            print(f"The name of the searched book is: {book['name']}")
        else:
            print("The book does not exist")
    elif x == 4:
        book_id = int(input("Type in ID :"))
        book = get_book(connection,book_id)
        if book:
            delete_a_book(connection,book_id)
        else:
            print("The book does not exist")
    elif x == 0:
        print("Goodbye")
        break
    else:
        print("Invalid input")


