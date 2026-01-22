pin=214214 # atm stores pin number
balance=100000

entered_pin = int(input("enter your pin:"))
if entered_pin==pin:
    while True:
        print("\n---- ATM MENU----")
        print("1. check balance")
        print("2. Deposit")
        print("3. withdraw")
        print("4. Exit")
        
        choice = int(input("Enter your choice: "))

        if choice == 1:
            print("Your balance is:", balance)

        elif choice==2:
            amount=int(input("Enter amount to deposit:"))
            if amount<=0:
                print("invalid deposit")
            else:
                balance +=amount
                print("Deposit successful")
        
        elif choice==3:
            amount=int(input("Enter the amount to withdraw:"))
            if amount <= 0:
                print("invalid withdrawl")
                elif amount > balance:
                print("Insufficient balance:")
            else:
                balance -=amount
                print("Please collect your cash:")

        elif choice==4:
            print("Thanks for using ATM ")
            break
        else:
            print("invalid choice")
else:
    print("Wrong pin access denied")

