name = "Biscuit"
hunger = 5
name2 = "Waffle"
hunger2 = 5

for day in range(1, 6):
    hunger = hunger + 2
    print(f"Day {day}. {name}: hunger {hunger}")
    hunger2 = hunger2 + 2
    print(f"Day {day}. {name2}: hunger {hunger2}")
    answer = input("Who eats? ")
    if answer == name:
        hunger = hunger - 4
    if answer == name2:
        hunger = hunger - 4
