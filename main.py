from library.library import Library
from library.book import PhysicalBook, EBook
from library.member import Member

lib = Library()

def menu():
    while True:
        print("\n===== Smart Library Menu =====")
        print("1. Add book")
        print("2. Add member")
        print("3. Borrow book")
        print("4. Return book")
        print("5. List books")
        print("6. List members")
        print("7. Save library")
        print("8. Load library")
        print("9. Exit")
        choice = input("Enter choice: ")

        try:
            if choice == "1":
                b_type = input("Book type (physical/ebook): ").strip().lower()
                b_id = input("Book ID: ").strip()
                title = input("Title: ").strip()
                author = input("Author: ").strip()
                if b_type == "physical":
                    copies = int(input("Number of copies: "))
                    lib.add_book(PhysicalBook(b_id, title, author, copies))
                else:
                    size = float(input("File size (MB): "))
                    lib.add_book(EBook(b_id, title, author, size))
                print("Book added!")

            elif choice == "2":
                m_id = input("Member ID: ").strip()
                name = input("Member name: ").strip()
                lib.add_member(Member(m_id, name))
                print("Member added!")

            elif choice == "3":
                m_id = input("Member ID: ").strip()
                b_id = input("Book ID: ").strip()
                lib.borrow_book(m_id, b_id)
                print("Book borrowed!")

            elif choice == "4":
                m_id = input("Member ID: ").strip()
                b_id = input("Book ID: ").strip()
                lib.return_book(m_id, b_id)
                print("Book returned!")

            elif choice == "5":
                print("Books in library:")
                for book in lib.books.values():
                    print(f" - {book}")

            elif choice == "6":
                print("Library members:")
                for member in lib.members.values():
                    print(f" - {member}")

            elif choice == "7":
                lib.save_to_file("data.json")
                print("Library saved!")

            elif choice == "8":
                lib.load_from_file("data.json")
                print("Library loaded!")

            elif choice == "9":
                print("Exiting...")
                break

            else:
                print("Invalid choice! Please enter a number 1-9.")

        except Exception as e:
            print(f"Error: {e}")

if __name__ == "__main__":
    menu()
