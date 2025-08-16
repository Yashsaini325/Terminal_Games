# World of games
import random
import time
def Dice_Rolling_Game():
    while (True):
        print("\n")
        print("****************✨  (Welcome to Dice Rolling Game) ✨ ****************")
        choose_1 = input("Want to play this game (Yes/No)🙂 : ").title()
        while (choose_1 != 'Yes' and choose_1 != 'No'):
            print("Invalid Choice, please enter (Yes / No) !!")
            choose_1 = input("Want to play this game (Yes/No)🙂 : ").title()
        if (choose_1 == "Yes"):
            time.sleep(2)
            dice_option = input("Press (D) to roll a dice🙂 : ").capitalize()
            while (dice_option != 'D'):
                print("Invalid Choice, please enter (D) to roll the dice !!")
                dice_option = input("Press (D) to roll a dice🙂 : ").capitalize()
            if (dice_option == "D"):
                Dice_Rolled = random.randint(1,6)
                time.sleep(2)
                print("Dice Rolled👍👍..")
                time.sleep(2)
                print("Now, your turn to guess the number😊😊..")
                guess_number = int(input("Enter your number(1,6) : "))
                if (guess_number == Dice_Rolled):
                    time.sleep(2)
                    print("You, Won the game..✨🏆🏆")
                else:
                    time.sleep(2)
                    print("You, lose the game..😒😒")
                    time.sleep(2)
                    print(f"The Dice number is {Dice_Rolled} and you guessed {guess_number}.")
        else:
            print("**🙌(Exited Game)🙌**")
            break
# ------------------------------------------------------------------------------------------------------------------            
def Rock_Paper_scissors():
    while (True):
        print("\n")
        print("*********✨  Welcome To (Rock,Paper,scissors) Game  ✨*****************")
        choice = input("Want to play this game (Yes/No) : ").title()
        if (choice == 'Yes'):
            choose = input("Enter your choice (Rock(R),Paper(P),scissors(S)) 😊😊 : ").capitalize()
            time.sleep(2)
            while ( choose != 'R' and choose != 'S' and choose != 'P'):
                print("Incorrect choice..")
                print("Please, enter (R) for Rock , (P) for Paper , (S) for scissors !!")
                choose = input("Enter your choice (Rock(R),Paper(P),scissors(S)) 😊😊 : ").capitalize()
            time.sleep(2)
            print(f"You choose {choose} 👍👍")
            time.sleep(2)
            print("Computer choosing..💻")
            time.sleep(2)
            computer_choose = random.choice(["R","P","S"])
            print(f"Computer Choose {computer_choose} 💻")
            if (choose == 'R' and computer_choose == 'S'):
                print("You Won the match..🏆🏆")
            elif (choose == 'P' and computer_choose == 'R'):
                print("You Won the match..🏆🏆")
            elif (choose == 'S' and computer_choose == 'P'):
                print("You Won the match..🏆🏆")
            elif (choose == computer_choose):
                print("It's a Tie !! 😒")
            else:
                print("You Lose the game 😒😒")
        else:
            print(" -- Exited Game --")
            break
# -----------------------------------------------------------------------------------------------------------------
def Battel_Game():
    while(True):
        print("\n")
        print("***************✨✨ Welcome to (Battel in Terminal Game) ✨✨**************")
        Game_Choice = input("Want to play this game (Yes/No) 🙂:  ").title()
        while (Game_Choice != 'Yes' and Game_Choice != 'No'):
            print("Invalid Input , Please enter (Yes/No) !!")
            Game_Choice = input("Want to play this game (Yes/No) 🙂: ").title()
        if (Game_Choice == 'Yes'):
            Player_name = input("Enter your Name 🙂 : ")
            HP_p1 = 100
            HP_comp = 100
            time.sleep(2)
            print(f"Hi, {Player_name}")
            time.sleep(2)
            Computer_choose = None  # Initialize Computer_choose (Means Initially holds a value).
            print("--😊😊 Let Start The Game 😊😊--")
            time.sleep(2)
            Turn = True
            while (HP_comp > 0 and HP_p1 > 0):
                print("\n")
                print(f"----- {Player_name} HP --> {HP_p1} -----")
                print(f"----- Computer HP --> {HP_comp} -----")
                time.sleep(2)
                if (Turn):
                    print("\n")
                    print(f"{Player_name}'s Turn..")
                    player_choice = input("You want to (Attack/Defence)").title()
                    time.sleep(2)
                    while (player_choice != 'Attack' and player_choice != 'Defence'):
                        print("Invalid Input, please choose (Attack / Defence) :")
                        player_choice = input("You want to (Attack/Defence)").title()
                    if (player_choice == 'Attack'):
                        print(f"{Player_name} Choose ({player_choice}) ✊✊")
                        time.sleep(2)
                        print("Generating Attack..✊")
                        time.sleep(2)
                        Player_Damage = random.randint(1,20)
                        if (Computer_choose == 'Defence'):
                            Computer_Defence = Player_Damage // 2
                            Player_Damage -= Computer_Defence
                        print(f"{Player_name} cause damage to computer by {Player_Damage} 😡😡")
                        HP_comp -= Player_Damage
                    Turn = False
                else:
                    time.sleep(2)
                    print("\n")
                    print("Computer Turn.. 💻")
                    Computer_choose = random.choice(['Attack','Defence'])
                    time.sleep(2)
                    print(f"Computer choose ({Computer_choose}) 💻")
                    if (Computer_choose == 'Attack'):
                        Compter_damage = random.randint(1,20)
                        if (player_choice == 'Defence'):
                            Player_Defence = Compter_damage // 2
                            Compter_damage -= Player_Damage
                        time.sleep(2)
                        print(f"Computer 💻 Damage you by {Compter_damage} 😡😡")
                        HP_p1 -= Compter_damage
                    Turn = True 
            time.sleep(2)
            if (HP_p1 <= 0):
                print("You Lose The Game..😒😒")
            else:
                print("You Won the Game..🏆🏆")
        else:
            print("-- Exited Game --")
            break



print("\n")
print("--------✌️  Welcome To The World Of Games  ✌️------")
print("\n")
print("Press (S) to Show the games !!")
print("Press (E) to exit this world !!")
print("\n")
choice = input("Press : ").title()
while (choice != 'S' and choice != 'E'):
    print("Invalid Choice, please enter (S) to start the games !!")
    choice = input("Press (S) to start the games : ").title()
while (True):
    if (choice == 'S'):
        print("-----------------------------------\n")
        print("1. Dice-Rolling-Guessing-Game")
        print("2. Rock-Paper-scissors Game")
        print("3. Battel-In-Terminal")
        print("4. Exit This World")
        print("-----------------------------------\n")
        num = int(input("Which Game you want to play (1, 2, 3, 4) : "))
        while (num != 1 and num != 2 and num!= 3 and num != 4):
            print("Invalid Choice, please enter the correct number (1, 2, 3, 4) !!")
            num = int(input("Which Game you want to play (1, 2, 3, 4) : "))
        if (num == 1):
            Dice_Rolling_Game()
        elif (num == 2):
            Rock_Paper_scissors()
        elif (num == 3):
            Battel_Game()
        else:
            print("-- Exited this world --")
            break

            
    else:
        print("-- Exited The World --")
        break
    



























