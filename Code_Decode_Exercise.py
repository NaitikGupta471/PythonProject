codeordecode = input("CODE/DECODE: ")
ccodeordecode = codeordecode.upper()
if ccodeordecode != "CODE" and ccodeordecode != "DECODE":
    print("You enter something else...")
    exit()
code = input("Enter your sentence here: ")
words = code.split(" ")
encryption = int(input("Input 1/2/3 for encrypt it(Like a codeword... Remember it): "))
random1 = "lkr"
random2 = "bxz"
random3 = "fmd"
if ccodeordecode == "CODE":
    nwords = []
    for word in words:
        if len(word)>=3:    
            appendcode = word[1:] + word[0]
            if encryption == 1:
                a = random1 + appendcode + random1
            elif encryption == 2:
                a = random2 + appendcode + random2
            else:
                a = random3 + appendcode + random3
            nwords.append(a)
        else:
            nwords.append(word[::-1])
    print(" ".join(nwords))
elif ccodeordecode == "DECODE":
    nwords = []
    for word in words:
        if len(word)>=3:
            ab = word[3:-3]
            ab = ab[-1] + ab[:-1]
            nwords.append(ab)
        else:
            nwords.append(word[::-1])
    print(" ".join(nwords))

input("Press anything to close the programm: ")