# Task 1
class Car:
    def __init__(self, model="", year=0, manufacturer="", engine_size=0.0, color="", price=0.0):
        self.model = model
        self.year = year
        self.manufacturer = manufacturer
        self.engine_size = engine_size
        self.color = color
        self.price = price

    def enter_info(self):
        self.model = input("Enter car's model: ")
        self.year = int(input("Enter year: "))
        self.manufacturer = input("Enter manufacturer: ")
        self.engine_size = float(input("Enter size of engine: "))
        self.color = input("Enter color: ")
        self.price = float(input("Enter price: "))

    def show_info(self):
        print(f"Model: {self.model}")
        print(f"Year: {self.year}")
        print(f"Manufacturer: {self.manufacturer}")
        print(f"Size of engine: {self.engine_size}")
        print(f"Color: {self.color}")
        print(f"Price: {self.price} $")


car1 = Car()
car1.enter_info()
car1.show_info()


# Task 2
class Book:
    def __init__(self, title="", year=0, publisher="", genre="", author="", price=0.0):
        self.title = title
        self.year = year
        self.publisher = publisher
        self.genre = genre
        self.author = author
        self.price = price

    def enter_info(self):
        self.title = input("Enter title: ")
        self.year = int(input("Enter year of publication: "))
        self.publisher = input("Enter publisher: ")
        self.genre = input("Enter genre: ")
        self.author = input("Enter author: ")
        self.price = float(input("Enter price: "))

    def show_info(self):
        print(f"Title: {self.title}")
        print(f"Year: {self.year}")
        print(f"Publisher: {self.publisher}")
        print(f"Genre: {self.genre}")
        print(f"Author: {self.author}")
        print(f"Price: {self.price} $")


book1 = Book()
book1.enter_info()
book1.show_info()


# Task 3
class Stadium:
    def __init__(self, name="", date="", country="", city="", capacity=0):
        self.name = name
        self.date = date
        self.country = country
        self.city = city
        self.capacity = capacity

    def enter_info(self):
        self.name = input("Enter stadium name: ")
        self.date = input("Enter opening date (dd.mm.yyyy): ")
        self.country = input("Enter country: ")
        self.city = input("Enter city: ")
        self.capacity = int(input("Enter capacity: "))

    def show_info(self):
        print(f"Stadium name: {self.name}")
        print(f"Opening date: {self.date}")
        print(f"Country: {self.country}")
        print(f"City: {self.city}")
        print(f"Capacity: {self.capacity}")


stadium1 = Stadium()
stadium1.enter_info()
stadium1.show_info()
