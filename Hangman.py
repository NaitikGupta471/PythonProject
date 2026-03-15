points = [0,100,200,500,700,1000,1500,2000,5000,8000,10000,15963.000]
Letters = ["Sometimes","Patience","Equality","Business","Selection","Consistancy","Political","Fundamental","Motivation","Discrimination","Carbohydrate"]
# print(len(points)-1,"=",len(Letters))
Level = 1
current_point = 0
for letter in Letters:
    space = len(letter[5:-1])
    print(f"\nLevel-{Level}")
    print(" ________________")
    print(" |          |")
    print(" |")
    print(" |")
    print(" |")
    print(" |")
    print(" |")
    print(" |")
    print("|_|")
    print(letter[0],"_",letter[2],"_ _",letter[5],"_ "*space)
    chance1 = input("You have Total Four chances to answer the word..\nEnter the word you think would it be: ")
    chance1 = chance1.capitalize()
    if chance1==letter:
        current_point = current_point+points[Level]
        print(f"Correct! Score = {current_point}")
    else:
        print(" ________________")
        print(" |       __|__")
        print(" |       |   |")
        print(" |       |___|")
        print(" |")
        print(" |")
        print(" |")
        print(" |")
        print("|_|")
        print("Hint: ",letter[0],"_",letter[2],"_ _",letter[5],"_ "*(space-1),letter[-1])
        chance2 = input("You have Three chances left: ")
        chance2 = chance2.capitalize()
        current_point = current_point-20
        if chance2==letter:
            current_point = current_point+points[Level]
            print(f"Correct! {letter[Level]}\nScore = {current_point}")
        else:
            print(" ________________")
            print(" |       __|__")
            print(" |       |   |")
            print(" |       |___|")
            print(" |         |")
            print(" |         |")
            print(" |")
            print(" |")
            print("|_|")
            print("Hint: ",letter[0],letter[1],letter[2],"_ _",letter[5],"_ "*(space-1),letter[-1])

            chance3 = input("You have Two chances left: ")
            chance3 = chance3.capitalize()
            current_point = current_point-50
            if chance3==letter:
                current_point = current_point+points[Level]
                print(f"Correct! Score = {current_point}")
            else:
                print(" ________________")
                print(" |       __|__")
                print(" |       |   |")
                print(" |       |___|")
                print(" |         |")
                print(" |    <----|---->")
                print(" |         |")
                print(" |")
                print("|_|")
                print("Hint: ",letter[0],letter[1],letter[2],"_",letter[4],letter[5],"_ "*(space-1),letter[-1])
                chance3 = input("You have only one chances left: ")
                chance3 = chance3.capitalize()
                current_point = current_point-100
                if chance3==letter:
                    current_point = points[Level]
                    print(f"Correct! Score = {current_point}")
                else:
                    print(" ________________")
                    print(" |       __|__")
                    print(" |       |   |")
                    print(" |       |___|")
                    print(" |         |")
                    print(" |    <----|---->")
                    print(" |         |")
                    print(" |        /{\}")
                    print("|_|      /  {\}")
                    print("The man have a fracture in the left leg...Ignore It")
                    input(f"You assume all of them wrong! You died\nCorrect answer is: {letter}\nTotal Score: {current_point}")
                    break
    Level = Level +1
