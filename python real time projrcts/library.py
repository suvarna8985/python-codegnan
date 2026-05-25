#Library Management System
class LibraryManagement():
    def __init__(self):
        self.contacts={}
    def add_book(self):
        book_id=int(input("Enter Book Id"))
        book_name=input("Enter Book Name")
        book_authorname=input("enter author name")
        quantity=int(input("Enter Quantity"))

        self.contacts[book_id]={
            "book_name":book_name,
            "book_authorname":book_authorname,
            "quantity":quantity

            }
        print("Book added successfully ")
    def update_book(self):
        book_id=int(input("Enter book id"))

        if book_id in self.contacts:
            old_quantity=self.contacts[book_id]["quantity"]
            print(old_quantity)
            new_quantity=int(input("enter new quantity"))
            self.contacts[book_id]["quantity"]=new_quantity
            print("Updated Quantity")
        else:
            print("Book Id is not available")
    def display_book(self):
        if not self.contacts:
            print("No Books available")
        else:
            for book_id,details in self.contacts.items():
                print("BOOK ID" ,book_id)
                print("Book Name", details["book_name"])
                print("Book AuthorName", details["book_authorname"])
                print("Quantity", details["quantity"])
                print("------------------------------")
    def delete_book(self):
        book_id=int(input("Enter Book Id"))

        if book_id in self.contacts:
            del  self.contacts[book_id]
            print("Deleted Successfully")
        else:
            print("Book not found")
            
    def issue_book(self):
        book_id=int(input("Enter book id"))
        
        if book_id in self.contacts:
            quantity=self.contacts[book_id]["quantity"]
            
            if quantity > 0:
                self.contacts[book_id]["quantity"] -= 1
                print("Book issued successfully")
            else:
                print("not issued")
        else:
            print("Book not available")

    def return_book(self):
        book_id=int(input("Enter Book id"))

        if book_id in self.contacts:
            self.contacts[book_id]["quantity"] += 1
            print("Book returned successfully")
        else:
            print("Book not found")
manager=LibraryManagement()
while True:
    print("1.Add Book")
    print("2.Update Book")
    print("3.Display Book")
    print("4.Delete Books")
    print("5.Issue Book")
    print("6.Return Book")
    print("7.Exit")

    choice =int(input("Enter u r choice"))
    if choice == 1:
        manager.add_book()
    elif choice == 2:
        manager.update_book()
    elif choice == 3:
        manager.display_book()
    elif choice == 4:
        manager.delete_book()
    elif choice == 5:
        manager.issue_book()
    elif choice == 6:
        manager.return_book()
    elif choice == 7:
        print("Exiting program")
    else:
        print("Book not found")
        
            
                
        











        
        
