import random
Choices=["rock" , "paper" , "scissors"]
print("\nWelcome to Rock,Paper and Scissors Game...")
while True:
    user_choice=input("\nchoose rock, paper or scissors : ").lower()
    if user_choice not in Choices:
        print("Invalid choice! please try Again...")
        continue
    computer_choice=random.choice(Choices)
    print(f"\nYou chooses:{user_choice}")
    print(f"\nComputer Chooses:{computer_choice}")
    if(user_choice==computer_choice):
        print("\nIt's a Tie...")
    elif(
        (user_choice=="rock" and computer_choice=="scissors")
     or (user_choice =="paper" and computer_choice=="rock")
     or(user_choice == "scissors" and computer_choice=="paper")
     ):
        print("\n You Win...")
    else:
        print("\nYou Lose!,Computer Wins...")
    play_again=input("\nYou want to play again?...(yes or no)\n").lower()
    if play_again == "no":
        print("\nThanks for Playing...")
        break
