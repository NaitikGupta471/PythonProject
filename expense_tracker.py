from functools import reduce
product_name = []
product_price = []
while True:
    print("Press exit anytime to close: ")
    choice = input("1. Add expense\n2. Generate Report/Invoice\nEnter your choice: ")
    if choice == "exit" and "Exit" and "EXIT":
        break
    elif int(choice) == 1:
        print("Enter your today expense... ")
        while True:
            a = input("Enter Name of the product: ")
            if a == "exit" and "Exit" and "EXIT":
                break
            else:
                b = int(input("Enter price of the product: "))
                product_name.append(a)
                product_price.append(b)
    elif int(choice) == 2:
        def sum():
            if product_name == []:
                input("Your cart is empty.")
            sumofproducts = reduce(lambda x,y: x+y,product_price)
            print("Your invoice:")
            for i in range(len(product_name)):
                print(f"{i+1}. {product_name[i]}: \t{product_price[i]}")
            print(f"Total Amount: \t{sumofproducts}\n")
        sum()
    else:
        print("Unknown choice.../n")