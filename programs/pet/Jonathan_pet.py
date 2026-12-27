class Pet:
    def __init__(self, name):
        self.name = name
        self.hunger = 5

    def feed(self):
        self.hunger = self.hunger - 4
        if self.hunger < 0:
            self.hunger = 0

    def mood(self):
        if self.hunger > 8:
            return "grumpy"
        else:
            return "happy"


pets = [Pet("Biscuit"), Pet("Waffle"), Pet("Pickle")]

for day in range(1, 6):
    for pet in pets:
        pet.hunger = pet.hunger + 2
        print(f"Day {day}. {pet.name}: hunger {pet.hunger}, {pet.mood()}")
    answer = input("Who eats? ")
    for pet in pets:
        if answer == pet.name:
            pet.feed()
