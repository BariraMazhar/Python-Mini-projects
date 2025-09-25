class Book:
    
    def __init__(self, title, author):
        self.title = title
        self.author = author
        self.is_available = True
        
        
    def __str__(self):
        status = "Available" if self.is_available else "Not Available"
        return f"{self.title} by {self.author}"
        

class Library:
    
    def __init__(self):
        self.Books = []
        
    def Add_book(self, book):
        self.Books.append(book)
        print(f"✅ Book '{book.title}' added to library.")
        
    def Show_all_books(self):
        print("\n📚 Library Books:")
        for book in self.Books:
            print(book)

    def Borrow_book(self, title):
        for book in self.Books:
            if book.title.lower() == title.lower() and book.is_available:
                book.is_available = False
                print(f"✅ You successfully borrowed '{book.title}'.")
                return
        print("⚠️ Book not available or doesn’t exist.")
    
    def Return_book(self, title):
        for book in self.Books:
            if book.title.lower() == title.lower() and not book.is_available:
                book.is_available = True
                print(f"✅ You Successfully returned'{book.title}'.")
                return
        print("⚠️ Invalid return request")
        




library = Library()               

while(True):
    print("--------------------------------------------------------------------------------")
    print("\nWelcome to Library! 📚")
    print("choose any one of the options:")
    print('1. Show all the Books of the library.')
    print('2. Borrow a Book from the library.')
    print('3. Return a Book to the library.')
    print('4. Add a Book to the library.\n')
    print("--------------------------------------------------------------------------------")
    choice = int(input())

    
    match(choice):
        case 1:
            if len(library.Books) == 0:
                print("Oops! Library is Empty.")
            else:
                library.Show_all_books()
        case 2:
            if len(library.Books) == 0:
                print("Oops! Library is Empty.")
            else:
                library.Show_all_books()
                book_title = input("Enter the name of the book you want to borrow: ")
                library.Borrow_book(book_title)
        case 3:
            if len(library.Books) == 0:
                print("Oops! Library is Empty.")
            else:
                book_title = input("Enter the name of the book you want to return: ")
                library.Return_book(book_title)
        case 4:
            title = input("Enter the name of the book you want to Add: ")
            author = input("Enter the name of author of the book: ")
            book  = Book(title, author)
            library.Add_book(book)
        case _:
            print("Not a valid choice")

        

    
    #For help: Copy the name of book and author from here for testing
     
        # Namal by Nimra Ahmad
        # The art of Being Alone by Renuka Guvrani
        # Rich Dad Poor Dad by Robert T. Kayosaki
        # 5 A.M club by Robin Sharma
        # Mushaf by Nimra Ahmad