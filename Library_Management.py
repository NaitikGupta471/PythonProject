choice = int(input("Do you want to see your all books.\nPress 1 for view\nPress 2 for not: "))
if choice == 1:
    with open("library.txt",'r') as file:
        print(f"\nYour books are: \n{file.read()}")
else:
    exit()
class library:
    def __init__(self):
        self.numbers = 0
        self.books = []
    
    def addbook(self,book):
        self.books.append(book)
        # self.books = len(self.books)
    
    def showInfo(self):
        print(f"The Library added {len(self.books)} books. The books are: ")
        for book in self.books:
             print(f"{book}")

l1 = library()
print("Adding/viewing books")
print("Press exit anytime to exit-/-")
while exit!= True:
    a = input("Enter the name of book: ")
    if a ==  "exit":
        break
    else:
        print("NOte: This is current information: ")
        l1.addbook(a)
        l1.showInfo()
        with open("library.txt",'a') as file:
            file.write(f"{a}\n")
