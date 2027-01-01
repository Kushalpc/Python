"""
Project Workflow:
1) Input from user(rock, paper, scissor)
2) Computer choice(random selection)
3) compare and result

"""


import random  #importing random module

item_list = ["Rock", "Paper", "Scissor"] #array for list of string

user_choice  = input("Enter your move: Rock, Paper, Scissor >>")
comp_choice = random.choice(item_list) #random choice from the list of array


print(f"User choice = {user_choice}, Computer choice = {comp_choice}")
# f before quotation tells python that expression inside{} should be evaluated

if user_choice == comp_choice:
  print("Both chooses same: = Match Tie")

elif  user_choice == "Rock":
  if comp_choice == "Paper":
    print("Paper Wraps Rock, Computer wins")
  else:
    print("Rock smashes Scissor, You win")

elif user_choice == "Paper":
  if comp_choice == "Rock":
     print("Paper Wraps Rock, You win")
  else:
    print("Scissor cuts Paper, Computer wins")

elif user_choice == "Scissor" :
  if comp_choice == "Rock" :
    print("Rock smashes Scissor, Computer wins")
  else:
    print("Scissor cuts Paper, You win")


