name = "Biscuit"
hunger = 5

for day in range(1, 6):
    hunger = hunger + 2
    print(f"Day {day}. {name}: hunger {hunger}")
    answer = input(f"Feed {name}? ")
    if answer == "yes":
        hunger = hunger - 4
