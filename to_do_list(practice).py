print("Press exit anytime to close:-")
work = int(input("How many subject of work do you have: "))
if work <=0:
     raise ValueError("You don't have any work...")
else:
    for i in range(1,work+1):
        subject = input("Enter the name of the subject of work: ")
        a = subject
        subject = []
        while True:
                task = input("Enter the task of this subject: ")
                if task == "exit" and "Exit":
                    break
                else: 
                    subject.append(task)
        print(f"Tasks you have in this Subject:\n{a}- {subject}")