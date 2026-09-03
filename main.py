import time
import random

options = ["Rock", "Paper", "Scissor"]

def start():
    for i in range(3, 0, -1):
        print()
        time.sleep(1)
        if i == 1:
            play()
            
            
def play():
  while True:
    computer = random.choice(options).lower()
    player = input(f"CHOOSE YOUR MOVE {options}: ").lower()
    print(f"COMPUTER CHOOSE: {computer} ")

    if player == computer:
      time.sleep(1)
      print("DRAW, TRY AGAIN...")
      print("")
    if player == "rock" and computer == "scissor":
      print("")
      print("YOU WIN!")
      break
    elif player == "rock" and computer == "paper":
      print("")
      print("YOU LOSE!")
      break
    elif player == "paper" and computer == "scissor":
      print("")
      print("YOU LOSE!")
      break
    elif player == "paper" and computer == "rock":
      print("")
      print("YOU WIN!")
      break
    elif player == "scissor" and computer == "paper":
      print("")
      print("YOU WIN!")
      break
    elif player == "scissor" and computer == "rock":
      print("")
      print("YOU WIN!")
      break
    else:
      print("WRONG INPUT")
      print("")
      
      
game = input("Do you want to play the GAME? (y/n) > ").lower()
if game == "y" or game == "yes" or game == "YES" or game == "Yes" or game == "yess":
  start()
else:
  print("OKAY!")
