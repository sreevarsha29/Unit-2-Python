balance = 0

while True:
    print("\n----- Bank Menu -----")
    print("1. Deposit")
    print("2. Withdraw")
    print("3. Check Balance")
    print("4. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        amount = float(input("Enter deposit amount: "))
        balance = balance + amount
        print("Amount deposited successfully")

    elif choice == 2:
        amount = float(input("Enter withdraw amount: "))
        if amount <= balance:
            balance = balance - amount
            print("Please collect your cash")
        else:
            print("Insufficient balance")

    elif choice == 3:
        print("Your Balance = Rs.", balance)

    elif choice == 4:
        print("Thank you for using Bank System")
        break

    else:
        print("Invalid choice")
