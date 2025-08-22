import random
class Player:
    def __init__(self, name):
        self.name = name
        self.total_score = 0
    def add_score(self, points):
        self.total_score += points
    def __str__(self):
        return f"{self.name}: {self.total_score} points"
class DiceGame:
    def __init__(self, max_score=10):
        self.players = []
        self.max_score = max_score
        self.winner = None
    def register_players(self):
        while True:
            try:
                num = int(input("Enter number of players (2-4): "))
                if 2 <= num <= 4:
                    break
                else:
                    print(" Please enter a number between 2 and 4.")
            except ValueError:
                print(" Invalid input. Please enter a number.")
        for i in range(num):
            name = input(f"Enter name for Player {i+1}: ")
            self.players.append(Player(name))
    def roll_dice(self):
        return random.randint(1, 6)
    def take_turn(self, player):
        print(f"\n {player.name}'s turn! Total Score: {player.total_score}")
        current_turn_score = 0
        while True:
            choice = input("Would you like to roll? (y to roll, any other key to stop): ").lower()
            if choice != 'y':
                player.add_score(current_turn_score)
                print(f"You stopped. +{current_turn_score} points added to your total.")
                break
            roll = self.roll_dice()
            print(f" You rolled a {roll}!")
            if roll == 1:
                current_turn_score = 0
                print(" You rolled a 1! Turn over, no points earned this turn.")
                break
            else:
                current_turn_score += roll
                print(f" Current Turn Score: {current_turn_score}")
        if player.total_score >= self.max_score:
            self.winner = player
    def display_scores(self):
        print("\n Current Scores:")
        for player in self.players:
            print(player)
        print("-" * 30)
    def play_game(self):
        print(" Welcome to the OOP-Based Dice Game!")
        self.register_players()

        while not self.winner:
            for player in self.players:
                self.take_turn(player)
                if self.winner:
                    break
            self.display_scores()
        print(f"\n Game Over! {self.winner.name} wins with {self.winner.total_score} points!")
if __name__ == "__main__":
    game = DiceGame(max_score=10)
    game.play_game()
