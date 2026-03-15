list1 = ["Naitik Gupta","Nitin Gupta","Jaya Gupta","Shivam Gupta","Aryan","Aditya","Varun Yadav","Aman","Gaurav","Ashish"]
import time
import random
a = 1
print("Seat availables = 10")
while a!=-1:
    randomno = random.randint(0,len(list1)-1)
    print(f"{a}. Hi, {list1[a-1]}")
    time.sleep(1)
    print(f"Adding {list1[a-1]}... ")
    time.sleep(2)
    print(f"Adding {list1[a-1]} successfully.\n")
    print(f"Seat availables = {10-a}")
    # time.sleep(1)
    # print(f"Anyone also trying to join...")
    time.sleep(3)
    a = a + 1
    if a == 11:
        print("10 player added successfully")
        input()
        break