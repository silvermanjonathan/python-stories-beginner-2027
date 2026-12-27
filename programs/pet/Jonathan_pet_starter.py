# Pet: starter file
#
# Every ____ is a blank for you to fill in.
# START: fill in the blanks that have no # in front of them, and run the program.
# For each STEP, search this file for its number, such as STEP 1.
#   PUT IN:   select the lines and press Command and / (Control and / on Windows) to take the # away.
#             Then fill in the blanks.
#   TAKE OUT: delete the lines.
# Run the program after every step. The times show where each step is in the video.
#
# START   0:00 to 0:22  Give a pet a number that goes up every day.
# STEP 1  1:07 to 1:16  Ask if the pet gets food.
# STEP 2  1:39 to 2:03  Copy the lines for a second pet. One copied line has a mistake in it. Can you find it?
# STEP 3  2:31 to 3:43  Write one plan, and build every pet from it.
# STEP 4  4:11 to 4:53  Put the eating inside the plan, and stop it at 0.
# STEP 5  5:18 to 5:29  Give every pet a mood. Look for None when you run it.
# STEP 6  6:17 to 6:23  Send the word back to the line that asked for it.
# STEP 7  6:46 to 6:48  Build one more pet from the plan.

# STEP 3: TAKE OUT these 2 lines.
name = "Biscuit"
hunger = ____
# STEP 2: PUT IN these 2 lines.  STEP 3: TAKE OUT these 2 lines.
# name2 = ____
# hunger2 = 5

# STEP 3: TAKE OUT these 3 lines.
for day in range(1, ____):
    hunger = hunger ____
    print(f"Day {day}. {name}: hunger {hunger}")
    # STEP 1: PUT IN these 3 lines.  STEP 2: TAKE OUT these 3 lines.
    # answer = ____(f"Feed {name}? ")
    # if answer ____ "yes":
    #     hunger = hunger ____
    # STEP 2: PUT IN these 7 lines.  STEP 3: TAKE OUT these 7 lines.
    # hunger2 = ____ + 2
    # print(f"Day {day}. {name2}: hunger {hunger2}")
    # answer = input("Who eats? ")
    # if answer == name:
    #     hunger = hunger - 4
    # if answer == ____:
    #     hunger = hunger - 4
# STEP 3: PUT IN these 4 lines.
# ____ Pet:
#     def __init__(self, name):
#         self.name = ____
#         ____.hunger = 5

    # STEP 4: PUT IN these 4 lines.
    # def ____(self):
    #     self.hunger = self.hunger - 4
    #     if self.hunger ____ 0:
    #         self.hunger = ____

    # STEP 5: PUT IN this line.
    # def mood(self):
        # STEP 5: PUT IN these 4 lines.  STEP 6: TAKE OUT these 4 lines.
        # if self.hunger > ____:
        #     print("grumpy")
        # else:
        #     print("happy")
        # STEP 6: PUT IN these 4 lines.
        # if self.hunger > 8:
        #     ____ "grumpy"
        # else:
        #     ____ "happy"


# STEP 3: PUT IN this line.  STEP 7: TAKE OUT this line.
# pets = [Pet("Biscuit"), Pet("Waffle")]
# STEP 7: PUT IN this line.
# pets = [Pet("Biscuit"), Pet("Waffle"), ____("____")]

# STEP 3: PUT IN this line.
# for day in range(1, 6):
    # STEP 3: PUT IN these 3 lines.  STEP 5: TAKE OUT these 3 lines.
    # for pet in ____:
    #     pet.hunger = pet.hunger + 2
    #     print(f"Day {day}. {pet.name}: hunger {pet.hunger}")
    # STEP 5: PUT IN these 3 lines.
    # for pet in pets:
    #     pet.hunger = pet.hunger + 2
    #     print(f"Day {day}. {pet.name}: hunger {pet.hunger}, {pet.____()}")
    # STEP 3: PUT IN this line.
    # answer = input("Who eats? ")
    # STEP 3: PUT IN these 3 lines.  STEP 4: TAKE OUT these 3 lines.
    # for pet in pets:
    #     if answer == ____.name:
    #         pet.hunger = pet.hunger - 4
    # STEP 4: PUT IN these 3 lines.
    # for pet in pets:
    #     if answer == pet.name:
    #         pet.____()
