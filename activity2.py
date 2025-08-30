# Activity 2: Polymorphism Challenge 🎭

class Car:
    def move(self):
        print("🚗 Driving on the road!")

class Plane:
    def move(self):
        print("✈️ Flying in the sky!")

class Boat:
    def move(self):
        print("🚤 Sailing on water!")

# Polymorphism in action
if __name__ == "__main__":
    vehicles = [Car(), Plane(), Boat()]
    for v in vehicles:
        v.move()
