class Book:
    def __init__(self,title,author,isbn):
        self.title=title
        self.author=author
        self.isbn=isbn
    def __str__(self):
        return f"title:{self.title}, Author:{self.author}, ISBN:{self.isbn}"


class Library:
    def __init__(self):
        self.books=[]

    def add_books(self,book):
        self.books.append(book)
        print("Book",book.title,"has been succesfully added")
    
    def view_books(self):
        if not self.books:
            print("No books in the library")
        else:
            for i in self.books:
                print(i)

    def search_book(self,query):
        found_books=[book for book in self.books if query.lower() in book.title.lower() or book.author.lower() or book.isbn ]
        if not found_books:
            print("No Books found")
        else:
            for book in found_books:
                print(book)

def main():
    lib=Library()
    while True:
        print("\n Library Memu")
        print("1.Add Menu")
        print("2.Show Books")
        print("3.Search Books")
        print("4.Exit")
        ch=int(input("Enter your choice(1,2,3,4):"))
        if ch==1:
            title=input("Enter book tile:")
            author=input("Enter book author:")
            isbn=input("Enter ISBN:")
            book=Book(title,author,isbn)
            lib.add_books(book)
        elif ch==2:
            lib.view_books()
        elif ch==3:
            query=input("Enter your query(title,author,isbn):" )
            lib.search_book(query)
        elif ch==4:
            print("Exiting the Library Application---")
            break
        else:
            print("Invalid option")
if __name__=="__main__":
    main()