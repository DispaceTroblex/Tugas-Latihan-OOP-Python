
class Car:
    def __init__(self, name, manufacturer, year, description):
        self.name = name
        self.manufacturer = manufacturer
        self.year = year
        self.description = description

    def info(self):
        print(f"Car name: {self.manufacturer} {self.name}")
        print(f"Description: {self.description}")
        print(f"Year released: {self.year}")

    def jalan(self):
        print(f"{self.manufacturer} {self.name} is driving on the road")


car1 = Car(
    "M3 GTR",
    "BMW",
    2001,
    "A high-performance version of the BMW 3 Series, designed"
)

car1.info()
car1.jalan()
