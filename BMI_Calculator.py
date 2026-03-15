print("Press exit anytime to close")
while True:
    height = input("Enter your height in cm: ")
    if height=="exit":
        print("Exit...")
        break
    else:
        weight = int(input("Enter your weight in kg: "))
        BMI = weight/((int(height)/100)*(int(height)/100))
        print(BMI)
        if BMI<18:
            print("You are underweight--Need to weight gain")
        elif BMI>18 and BMI<25:
            print("Normal")
            if BMI>18 and BMI<20:
                print("You are in lower Normal.So your weight can be reduced anytime.MY Suggestion: Make it between 20-23.")
            elif BMI>20 and BMI<23:
                print("You are Perfectily Fit.")
            else:
                print("You are in upper Normal.So your weight can be increased anytime.MY Suggestion: Make it between 20-23.")
        elif BMI>25 and BMI<30:
            print("You are overweight--Need to loose gain")
        elif BMI>30:
            print("Obesity")
        else:
            raise ValueError("Wait! Something went wrong--Please try again...")
            