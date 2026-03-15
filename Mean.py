def average(*number):
    sum = 0
    print(f"You have enter total {len(number)} numbers.")
    for i in number:
        sum = sum + i
    return sum/len(number)
    
a = average(52,546,564,65,45,54,3,8,61,8,21,45,89,12,655)  #Enter your number Here inside the brackets<--
print(f"Mean is: {a}")
input("Enter anything to close...")