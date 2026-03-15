import time
a = time.time()
Name = str(input("Enter Your Name: "))
time1= time.strftime('%H:%M:%S')
time2 = time.strftime('%D %H:%M:%S')
print(time2)
hour = int(time.strftime('%H'))
Name1 = Name.upper()
Name2 = Name.capitalize()
if Name1 == "NAITIK GUPTA" or Name1 == "NAITIK":
    if (hour>= 0 and hour<12):
        print("Good Morning,",Name2)
    elif (hour>=12 and hour<17):
        print("Good Afternoon,",Name2)
    elif (hour>=17 and hour<20):
        print("Good Evening,", Name2)
    elif (hour>=20 and hour<24):
        print("Good Night,", Name2)
    else:
        print("w|ho are YOu")
    print("Nice to meet you!")
else:
    print("I don't recognise you!", Name2)
    print("By the way, Nice to meet you!")
print("You spent here total",time.time()-a,"seconds")
input("Enter anything to close: ")
# print(a)
# print(time.time())