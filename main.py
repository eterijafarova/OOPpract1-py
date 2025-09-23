# Task 1
class Car:
    def __init__(self, model, year, manufacturer, engine_size, color, price):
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

    def __add__(self, other):
        return self.price + other.price

    def __ge__(self, other):
        return self.year >= other.year


car1 = Car()
car2 = Car("F10", 2017, "BMW", 72, "Silver", 520000)
car1.enter_info()
car1.show_info()
print(f"Total price for 2 cars: {car1 + car2}")
print(car1 >= car2)

# Task 2
class Book:
    def __init__(self, title, year, publisher, genre, author, price):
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

    def __len__(self):
        return len(self.title)

    def __str__(self):
        return f'Book("{self.title}", genre: {self.genre}, author - {self.author}, price: {self.price}.)'

    def __lt__(self, other):
        return self.price < other.price


book1 = Book()
book2 = Book("1984", 1949, "Secker & Warburg", "Dystopia", "G.Orwell", 16.99)
book1.enter_info()
book1.show_info()
print(len(book1))
print(str(book2))
print(book1 < book2)


# Task 3
class Stadium:
    def __init__(self, name, date, country, city, capacity):
        self.name = name
        self.date = date
        self.country = country
        self.city = city
        self.capacity = capacity

    def enter_info(self):
        self.name = input("Enter name of stadium: ")
        self.date = input("Enter opening date (dd.mm.yyyy): ")
        self.country = input("Enter country: ")
        self.city = input("Enter city: ")
        self.capacity = int(input("Enter capacity: "))

    def show_info(self):
        print(f"Name of stadium: {self.name}")
        print(f"Opening date: {self.date}")
        print(f"Country: {self.country}")
        print(f"City: {self.city}")
        print(f"Capacity: {self.capacity}")

    def __ne__(self, other):
        return self.capacity != other.capacity

    def __bool__(self):
        return self.capacity > 0


stadium1 = Stadium()
stadium2 = Stadium("Baku Olympic Stadium", "06.03.2015", "Azerbaijan", "Baku", 69400)
stadium1.enter_info()
stadium1.show_info()
print(stadium1 != stadium2)
print(bool(stadium2))
