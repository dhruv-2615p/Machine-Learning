class Book:
    def __init__(self, category, title):
        self.category = category
        self.title = title

    def print_category(self):
        print("The book category is:", self.category)
        print("The book title is:", self.title)

class eBook(Book):
    def __init__(self, category, title, price):
        super().__init__(category, title)
        self.price = price

    def print(self):
        super().print_category()
        print("The eBook price is:", self.price)

book = eBook("Science", "Dune", 9.99)
book.print()