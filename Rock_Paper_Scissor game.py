username = input("Enter your name: ")
username = username.capitalize()
import random
while exit != True:
    randomno = random.randint(1,3)
    userinput = int(input("Enter Your choice from 1-3(Here,1-Rock,2-Paper,3-Scissor): "))
    if userinput == 1:
        print(f"You choose: Rock")
    if userinput == 2:
        print(f"You choose: Paper")
    if userinput == 3:
        print(f"You choose: Scissor")
    if randomno == 1:
        print(f"Computer choose: Rock")
    if randomno == 2:
        print(f"Computer choose: Paper")
    if randomno == 3:
        print(f"Computer choose: Scissor")
    if userinput >3:
        print("Enter a small number (between 1-3)")
    if userinput == 0:
        print("0 is not valid.")
    else:
        if userinput == randomno:
            print("Its Tie!")
        else:
            if randomno == 1 and userinput == 2:
                print(f"'{username} wins'. Your paper cover his small Rock")
            elif randomno == 1 and userinput == 3:
                print(f"'{username} Lose'. Your scissor is not so sharp to cut his Rock")
            elif randomno == 2 and userinput == 1:
                print(f"'{username} Lose'. Your small Rock gets covered by his paper")
            elif randomno == 2 and userinput == 3:
                print(f"'{username} wins'. Your scissor cuts his paper.")
            elif randomno == 3 and userinput == 1:
                print(f"'{username} wins'. Your Rock cannot be cut with his blunt scissor")
            elif randomno == 3 and userinput == 2:
                print(f"'{username} Lose'. Your paper gets cut by his Scissor.")
            else:
                TypeError("Something went wrong with this game try again later...")