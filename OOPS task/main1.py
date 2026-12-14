#Question 1: Library Management System
#Concepts: Encapsulation + Classes and Objects
#Create a class Library with the following attributes:

#__book_name
#__author
#__available_copies

#Requirements:
#1. Create a constructor to initialize book details.
#2. Create a method borrow_book () that decreases available copies by 1.
#3. If no copies are available, display an appropriate message.
#4. Create a method return_book() that increases available copies by 1.
#5. Create a getter method to display available copies.
#6. Prevent direct modification of available copies.

.
class Library:
    def __init__(self, book_name, author, available_copies):
        self.__book_name = book_name
        self.__author = author
        self.__available_copies = available_copies

    def borrow_book(self):
        if self.__available_copies > 0:
            self.__available_copies -= 1
            print(f"You purchased {self.__book_name}' by {self.__author}")
        else:
            print(f"No copies of {self.__book_name}")

    def return_book(self):
        self.__available_copies += 1
        print(f"You returned {self.__book_name}")

    def get_available_copies(self):
        return self.__available_copies

book = Library("Harry Potter", "J K Rowling", 2)
book.borrow_book()
book.borrow_book()
book.borrow_book()     
book.return_book()
book.__available_copies=100
print("Available copies:", book.get_available_copies())
