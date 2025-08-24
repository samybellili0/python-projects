x = input("do you want to play a game? ")

if x == "yes":
    print("playing a game")
    x = input("you are a knight in an adventure game to save the princess, you entred a forest, do you want to go left or right? ")

    if x == "right":
        print("you died")
        quit()
    elif x == "left":
        print("you enter a cave, you see a dragon, do you want to fight or run? ")

        if x == "fight":
            print("you died")
            quit()
        elif x == "run":
            print("you escaped")
            x = input("you are in a zone full of goblins, do you want to fight or run? ")

            if x == "fight":
                print("you killed them all congrats")
                x = input("you are now in the wizard tower, do you want to fight or run? ")

                if x == "fight":
                    print("you saved the princess \n you win")
                elif x == "run":
                    print("you are a fucking loser")
                    quit()
            elif x == "run":
                print("you died")
                print("game over")
                quit()
            else:
                print("invalid answer")
                quit()
else:
    print("not playing a game")
    quit()