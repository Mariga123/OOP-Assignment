# Assignment 1: Design Your Own Class 🏗️

# Parent class
class Smartphone:
    def __init__(self, brand, model, battery):
        self.brand = brand
        self.model = model
        self.__battery = battery   # Encapsulation: private attribute

    def call(self, number):
        print(f"{self.brand} {self.model} is calling {number}...")

    def battery_status(self):
        print(f"Battery level: {self.__battery}%")

# Child class (Inheritance)
class GamingPhone(Smartphone):
    def __init__(self, brand, model, battery, cooling_system):
        super().__init__(brand, model, battery)  # inherit from parent
        self.cooling_system = cooling_system

    # Polymorphism: overriding method
    def call(self, number):
        print(f"{self.brand} {self.model} is making a gaming call to {number} with {self.cooling_system} cooling!")

# Example usage
if __name__ == "__main__":
    phone1 = Smartphone("Samsung", "S23", 85)
    phone2 = GamingPhone("Asus", "ROG Phone 6", 100, "liquid")

    phone1.call("0742249975")
    phone1.battery_status()

    phone2.call("0770774223")
    phone2.battery_status()
