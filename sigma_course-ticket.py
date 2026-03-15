import random
randomno = random.randint(1,79)
# format-----------
Train_name = "Sigma Web Devlopment Express"
Train_no = "01001"
From = "Zero Junction"
To = "Hero Junction"
Loco_pilot = "Harry"
Name = input("Enter your Name: ")
Age = int(input("Enter your Age: "))
# Ticket---------------
print(f'''
__________________________________
|{Train_name}    |
|Train-No: {Train_no}                 |
|    from               To       |
|{From} --> {To} |
|Loco-Pilot name:  {Loco_pilot}         |
|Your seat no: {randomno}                |
|Name: {Name}    Age: {Age}         |
|                                |
|    Ticket Confirmed            |
|________________________________|
''')
input("Press Enter to close: ")