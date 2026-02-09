import camelcase

class User:
    def __init__(self,name,password):
        self.name = name
        self.__password = password

    def user_data(self):
        print(f'User name: {self.name} and Password: {self.__password}')

    def view_data(self):
        print(f'{self.name} is viewing all the books.')

class Librarian(User):

    def __init__(self,name,password):
        super().__init__(name,password)
        self.library = Library()

    def add_book(self,book):
        self.library.add_book(book)
        print(f'{self.name} has added the book {book}')
        print(self.library.Book_list)

class Library:
    Book_list = []
    global c
    c = camelcase.CamelCase()

    def add_book(self,book):
        self.Book_list.append(book)
        print(f'{c.hump(book)} has been added to the book list.')

    def remove_book(self,book):

        if book in self.Book_list:
            self.Book_list.remove(book)
            print(f'{book} has been removed from the book list.')
            print(f'{self.name} has borrowed the book {book}')
        else:
            print("Book is not available in the library.")

class Member(User):
    def __init__(self,name,password, score):
        super().__init__(name,password)
        self.score = score
        self.user = Library()

    def set_password(self,oldPassword, newPassword):
        self.oldPassword = oldPassword
        self.__password = newPassword
        print(f'The password has been updated from {self.oldPassword} to {self.__password}')

    def get_password(self):
        return self._User__password

    def get_member_data(self):
        print(f'Member name is {self.name} and has the password {self.get_password()}')

    def borrow_book(self,book):
        self.user.remove_book(book)




l = Librarian("Selena",123)
l.view_data()
l.add_book("Mount Albama")
l.add_book("west virginia")
l.add_book("Country road")

m = Member("Tisha",34,100)
m.get_member_data()
m.set_password(34,36)
m.borrow_book("Keleseen")

