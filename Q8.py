# Class to represent a Player
class Player:

    # Constructor to initialize player details
    def __init__(self, name, score, level):
        self.name = name
        self.score = score
        self.level = level

    # Method to increase player's score
    def increase_score(self, points):
        self.score += points
        print("Score increased by", points)

    # Method to increase player's level
    def level_up(self):
        self.level += 1
        print("Congratulations! Level Up!")

    # Method to display player's progress
    def show_progress(self):
        print("Player Name :", self.name)
        print("Score       :", self.score)
        print("Level       :", self.level)
        print("--------------------------")


# Creating a Player object
player1 = Player("Rahul", 100, 1)

# Displaying initial progress
player1.show_progress()

# Updating score and level multiple times
player1.increase_score(50)
player1.level_up()

player1.increase_score(100)
player1.level_up()

player1.increase_score(75)

# Displaying final progress
player1.show_progress()