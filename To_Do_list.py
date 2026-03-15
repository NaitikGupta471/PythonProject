from functools import reduce
tasks = []
p = []
# Add Task-----------------------------------------------------
def add_task():
    print("Type exit anytime to close...")
    while True:
        add_task1 = input("Enter your task: ")
        add_task = add_task1.capitalize()
        if add_task =="Exit":
            break
        else:
            tasks.append(add_task)
    print("Your tasks was added")
# Remove Task-----------------------------------------------------
def remove_task():
    print("Type exit anytime to close...")
    while True:
        remove_task = input("Enter your task number to be removed(Don't know task number? Press exit and type 4 for task number): ")
        if remove_task == "exit" and "Exit":
            break
        if int(remove_task)>0 and int(remove_task)<=len(tasks):
            a = tasks[int(remove_task)-1]
            tasks.remove(a)
            print(f"Your task- '{a}' was removed from the To-Do list")
            print(f"Total tasks left: {len(tasks)}")
        else:
            print("You have no task at this number: ")
# Complete Task-----------------------------------------------------
def mark_done():
    print("Type exit anytime to close...")
    point = 0
    while True:
        mark_task = input("Enter your task number to be mark as done(Don't know task number? Press exit and type 4 for task number): ")
        if mark_task == "exit" and "Exit":
            break
        if int(mark_task)>0 and int(mark_task)<=len(tasks):
            a = tasks[int(mark_task)-1]
            tasks.remove(a)
            print(f"Your task- '{a}' was marked as completed and was removed from the To-Do list")
            print(f"Total tasks left: {len(tasks)}")
            point = point +1
            print(f"Earned {point} point/s")
        else:
            print("You have no task at this number: ")
    p.append(point)
# View Task-----------------------------------------------------
def view_task():
    i = 1
    print("Your tasks are as follows: ")
    for task in tasks:
        print(f"{i}. {task}")
        i =i+1
print("\t\t\t\t\t\tTo-Do List Application")
print("\t\t\t\t\t\t----------------------")
while True:
    print("\n")
    choice = int(input("Press 1 for enter a task\nPress 2 for remove a task\nPress 3 for mark a task as completed\nPress 4 to view your all tasks\nPress 5 to see your total points: "))
    if choice == 1:
        add_task()
    elif choice == 2:
        remove_task()
    elif choice == 3:
        mark_done()
    elif choice == 4:
        view_task()
    elif choice == 5:
        sumofnumbers = reduce(lambda x,y: x+y,p)
        print(f"Total Points: {sumofnumbers}")
    else:
        print("Unknown choice...")