exit=False
while exit!=True:
    TableStart = 1
    TableOf = int(input("Enter your Number: "))
    TableEnd = 10
    while TableStart<=TableEnd:
        print(TableOf,"x",TableStart,"=",TableStart*TableOf)
        TableStart=TableStart+1