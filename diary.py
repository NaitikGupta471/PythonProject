choice = int(input("Press 1 for 'Read'\nPress 2 for 'Write'\nWould you want to read or write: "))
if choice == 1:
    with open("Day Diary.txt",'r') as a:
        print(a.read())
        input()
elif choice == 2:
    Day = input("Enter today's date(DD/MM/YYYY): ")
    thought = input("Enter your day: ")
    with open("Day Diary.txt",'a') as file:
        file.write(f"{Day}: {thought}\n")
        input("Your day was written in your personal diary\nPress enter to close: ")
else:
    input("Unknown Choice...")