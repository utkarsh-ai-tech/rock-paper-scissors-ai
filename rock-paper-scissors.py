
import random

choices = ["rock", "paper", "scissors"]
player_history = []

score = 0

while True:
    player = input("Enter rock, paper, scissors (or exit): ")
    player = player.strip().lower()

    if player == "exit":
        break

    if player not in choices:
        print("invalid choise, try again")
        continue
    
    if len(player_history) > 0:
        most_common = max(set(player_history), key=player_history.count)

        if most_common == "rock":
            ai = "paper"
        elif most_common == "paper":
            ai = "scissors"
        else:
            ai = "rock"
    else:
        ai = random.choice(choices)


    print("YOU CHOSE: ", player)
    print("AI CHOSE:", ai)

    if player == ai:
         result = "DRAW"
    elif (player == "rock" and ai == "scissors") or \
         (player == "paper" and ai == "rock") or \
         (player == "scissors" and ai == "paper"):
         result = "YOU WIN!"
    else:
        result = "YOU LOSE!"
    

    if result == "YOU WIN!":
        score += 1
    elif result == "YOU LOSE!":
        score -= 1
    
    print(result)
    print("Score: ", score)
    print(".......................")
    last_player_move = player
   