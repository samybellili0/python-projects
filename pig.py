import random

def roll():
    return random.randint(1,6)

while True:
    players = input("Enter the number of players (2-4): ")
    if players.isdigit():
        players = int(players)
        if 2 <= players <= 4:
            break
        else:
            print("try again")

max_score = 50
player_scores = [0 for _ in range(players)]

print (player_scores)

while max(player_scores) < max_score:
    

    for player_idx in range(players):
        print("\nPlayer ", player_idx + 1, " turn \n")
        current_score = 0

        while True:
            should_roll = input("Roll the dice? (y/n): ")
            if should_roll.lower() == "y":
                value = roll()
                if value == 1:
                    print("you turne is done u rolled 1")
                    current_score = 0
                    break
                else: 
                    current_score += value 
                    print("You Rolled a ", value)

            print("Your score is: ", current_score)

        player_scores[player_idx] += current_score
        print("your score is ", player_scores[player_idx])
