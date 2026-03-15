l1 = []
text = input("Enter your sentence here: ")
words = text.split(" ")
for i in words:
    if i in l1:
        pass
    else:
        times = words.count(i)
        print(f"The word '{i}': {times} times.")
        l1.append(i)
print("Done! Nice to meet you... See you soon!")
