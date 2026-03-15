from functools import reduce
from time import sleep
sentence = input("Enter your sentence: ")
words = sentence.split(" ")
# Total words-------------------------------------------------------------------
print(f"Total words: {len(words)}")

# Total Character(including spaces)---------------------------
z = 0
for word in words:
    z = z + 1
    for character in word:
        z = z + 1
print(f"Total Character: {z-1}")

# Word Counter----------------------------
x = int(input("Word containing times... Do you want to generate or not. \n Press 1 for yes:\n Press 2 for not: "))
l1 = []
if x == 1: 
    print("Ok generating...")
    sleep(1)
    for i in words:
        if i in l1:
            pass
        else:
            times = words.count(i)
            print(f"{i}: {times} times.")
            l1.append(i)
elif x == 2: 
    print("Ok! I just leave it!")
else:
    print("Unknown Choice...")

# Code number of a specific word-------------------------------------------
l2 = []
print("Make any word into a code(press 'exit' to close): ")
h = input("Type the word you want to generate code: ")
h2 = h.upper()
for y in h2:
    # print(y)
    if y == "A" and 'a':
        num = 1
    elif y == "B" and 'b':
        num = 2
    elif y == "C" and 'c':
        num = 3
    elif y == "D" and 'd':
        num = 4
    elif y == "E" and 'e':
        num = 5
    elif y == "F" and 'f':
        num = 6
    elif y == "G" and 'g':
        num = 7
    elif y == "H" and 'h':
        num = 8
    elif y == "I" and 'i':
        num = 9
    elif y == "J" and 'j':
        num = 10
    elif y == "K" and 'k':
        num = 11
    elif y == "L" and 'l':
        num = 12
    elif y == "M" and 'm':
        num = 13
    elif y == "N" and 'n':
        num = 14
    elif y == "O" and 'o':
        num = 15
    elif y == "P" and 'p':
        num = 16
    elif y == "Q" and 'q':
        num = 17
    elif y == "R" and 'r':
        num = 18
    elif y == "S" and 's':
        num = 19
    elif y == "T" and 't':
        num = 20
    elif y == "U" and 'u':
        num = 21
    elif y == "V" and 'v':
        num = 22
    elif y == "W" and 'w':
        num = 23
    elif y == "X" and 'x':
        num = 24
    elif y == "Y" and 'y':
        num = 25
    elif y == "Z" and 'z':
        num = 26
    l2.append(num)
# print(l2)
def code():
    sumofnumbers = reduce(lambda x,y: x+y,l2)
    print(sumofnumbers)
if h == "exit" and "Exit":
    print("Exit..")
else:
    if h in sentence:
        code()
        print(f"! This is your code word.")
    else:
        choice = int(input("You are requesting to generate code word for external word that was not present in the given sentence...\n Press 1 to generate the code word anyway:\n Press 2 to not generate the code word: "))
        if choice == 1:
            print(f"Your word code for {h} is ")
        else:
            print("OK")
sleep(2)

input("Press any key to close this programm: ")