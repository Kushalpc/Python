"""
Project Workflow:
1) Input from user(rock, paper, scissor)
2) Computer choice(random selection)
3) compare and result

"""


import random  #importing random module

item_list = ["Rock", "Paper", "Scissor"] #array for list of string

games = int(input("Enter the number of games:"))
user_counter = 0
comp_counter = 0




# f before quotation tells python that expression inside{} should be evaluated

for i in range(games):
  print(f"Game: {i+1}")
  user_choice  = input("Enter your move: Rock, Paper, Scissor >>")
  comp_choice = random.choice(item_list) #random choice from the list of array
  print(f"User choice = {user_choice}, Computer choice = {comp_choice}")
  if user_choice == comp_choice:
    print("Both chooses same: = Match Tie")
    user_counter += 1
    comp_counter += 1

  elif  user_choice == "Rock":
    if comp_choice == "Paper":
      print("Paper Wraps Rock, Computer wins")
      comp_counter +=1
    else:
      print("Rock smashes Scissor, You win")
      user_counter +=1

  elif user_choice == "Paper":
    if comp_choice == "Rock":
      print("Paper Wraps Rock, You win")
      user_counter +=1
    else:
      print("Scissor cuts Paper, Computer wins")
      comp_counter += 1

  elif user_choice == "Scissor" :
    if comp_choice == "Rock" :
      print("Rock smashes Scissor, Computer wins")
      comp_counter += 1
    else:
      print("Scissor cuts Paper, You win")
      user_counter +=1

  print(f"You: {user_counter} || Computer: {comp_counter}")


if user_counter > comp_counter:
  print("Congratulations you win!!")
elif user_counter == comp_counter:
  print("It is a tie")
else:
  print("You lost!!")
