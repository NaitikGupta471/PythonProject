'''                                                                            Find the Hidden Number
                                                                               -----------------------
How to Play:
1) Click F5 to start and then click Enter.
2) Then Find the number, The number will be between 1 to 100...'''

print("\t\t\t\t\t\tFind the Hidden Number")
print("\nEnter Any Number to start finding(Hint: choose 50 at 1st time): \n")
import random
exit = False
while exit != True:
    randNo = random.randint(1,100)
    number = None
    gusses = 0
    while number != randNo:
        gusses += 1
        number = int(input("Enter your number: "))
        if randNo == number:
            print("Yay! You did it!")
        else:
            if number<randNo:
                print("No, Enter greater number!")
            if number>randNo:
                print("No, Enter a smaller number!")

    print("yes, The hidden number no is",randNo,".")
    print("You guiss the number in",gusses,"gusses\n\n")
    print("Let's Play Again---,\n")

