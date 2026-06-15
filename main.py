import sqlite3

conn = sqlite3.connect("library.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS books (
    name TEXT,
    issued INTEGER
)
""")
conn.commit()

while True:
    print("\n===== LIBRARY MENU =====")
    print("1. Add Book")
    print("2. View Books")
    print("3. Search Book")
    print("4. Issue Book")
    print("5. Return Book")
    print("6. Delete Book")
    print("7. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        name = input("Enter book name: ")
        cursor.execute("INSERT INTO books VALUES (?, 0)", (name,))
        conn.commit()
        print("Book added!")

    elif choice == "2":
        cursor.execute("SELECT * FROM books")
        rows = cursor.fetchall()

        if not rows:
            print("No books available")
        else:
            for r in rows:
                status = "Issued" if r[1] else "Available"
                print(f"- {r[0]} ({status})")

    elif choice == "3":
        name = input("Enter book name to search: ")
        cursor.execute("SELECT * FROM books WHERE name=?", (name,))
        book = cursor.fetchone()

        if book:
            print("Book found!")
        else:
            print("Book not found")

    elif choice == "4":
        name = input("Enter book name to issue: ")
        cursor.execute("SELECT issued FROM books WHERE name=?", (name,))
        book = cursor.fetchone()

        if book:
            if book[0] == 0:
                cursor.execute("UPDATE books SET issued=1 WHERE name=?", (name,))
                conn.commit()
                print("Book issued!")
            else:
                print("Already issued!")
        else:
            print("Book not found")

    elif choice == "5":
        name = input("Enter book name to return: ")
        cursor.execute("SELECT issued FROM books WHERE name=?", (name,))
        book = cursor.fetchone()

        if book:
            if book[0] == 1:
                cursor.execute("UPDATE books SET issued=0 WHERE name=?", (name,))
                conn.commit()
                print("Book returned!")
            else:
                print("Book was not issued!")
        else:
            print("Book not found")

    elif choice == "6":
        name = input("Enter book name to delete: ")
        cursor.execute("DELETE FROM books WHERE name=?", (name,))
        conn.commit()
        print("Book deleted!")

    elif choice == "7":
        print("Exiting...")
        break

    else:
        print("Invalid choice")