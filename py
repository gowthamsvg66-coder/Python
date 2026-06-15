file_name = "bank.txt"
def create_account():
    acc_no = input("Enter Account Number: ")
    name = input("Enter Name: ")
    balance = input("Enter Initial Balance: ")
    with open(file_name, "a") as f:
        f.write(acc_no + "," + name + "," + balance + "\n")
    print("Account created successfully!\n")
def deposit():
    acc_no = input("Enter Account Number: ")
    amount = float(input("Enter amount to deposit: "))
    updated_data = []
    found = False
    with open(file_name, "r") as f:
        for line in f:
            data = line.strip().split(",")
            if data[0] == acc_no:
                data[2] = str(float(data[2]) + amount)
                found = True
                print("Amount deposited successfully!")
            updated_data.append(",".join(data))
    if found:
        with open(file_name, "w") as f:
            for line in updated_data:
                f.write(line + "\n")
    else:
        print("Account not found!")
def withdraw():
    acc_no = input("Enter Account Number: ")
    amount = float(input("Enter amount to withdraw: "))
    updated_data = []
    found = False
    with open(file_name, "r") as f:
        for line in f:
            data = line.strip().split(",")
            if data[0] == acc_no:
                balance = float(data[2])
                found = True
                if balance >= amount:
                    data[2] = str(balance - amount)
                    print("Withdrawal successful!")
                else:
                    print("Insufficient balance!")
            updated_data.append(",".join(data))
    if found:
        with open(file_name, "w") as f:
            for line in updated_data:
                f.write(line + "\n")
    else:
        print("Account not found!")
def check_balance():
    acc_no = input("Enter Account Number: ")
    with open(file_name, "r") as f:
        for line in f:
            data = line.strip().split(",")
            if data[0] == acc_no:
                print("Name:", data[1])
                print("Balance:", data[2])
                return
    print("Account not found!")
while True:
    print("\n--- Banking System ---")
    print("1. Create Account")
    print("2. Deposit")
    print("3. Withdraw")
    print("4. Check Balance")
    print("5. Exit")
    choice = input("Enter your choice: ")
    if choice == "1":
        create_account()
    elif choice == "2":
        deposit()
    elif choice == "3":
        withdraw()
    elif choice == "4":
        check_balance()
    elif choice == "5":
        print("Thank you!")
        break
    else:
        print("Invalid choice!")
