import random
emplist = []
exit = False
number = int(input("How many password you want to generate: "))
i = 0
while i != number:   
    randomno = random.randint(15452,45666191)
    randomno2 = random.randint(1,10)
    if randomno2 ==1:
        randomalpha = "janfjao"
    if randomno2 ==2:
        randomalpha = "htioqrn"
    if randomno2 ==3:
        randomalpha = "ahlfkgs"
    if randomno2 ==4:
        randomalpha = "nadfofg"
    if randomno2 ==5:
        randomalpha = "sklrudb"
    if randomno2 ==6:
        randomalpha = "oipqnq"
    if randomno2 ==7:
        randomalpha = "nvslch"
    if randomno2 ==8:
        randomalpha = "vahjou"
    if randomno2 ==9:
        randomalpha = "jfsajn"
    if randomno2 ==10:
        randomalpha = "navnso"
    a = randomalpha + "@" + str(randomno)
    password = a
    print(password)
    emplist.append(password)
    i = i + 1
input("Copy the password whom you liked...")
# print("Your password was saved: ")
# check = int(input("Press 1 for view passwords: \n or anything other to close: "))
# if check == 1:
#     print(emplist)
# else:
#     raise ValueError("something went wrong")