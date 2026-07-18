def show_balance(balance):
    print(f"Your balance is ${balance:.2f}")

def deposit():
    amount = float(input("Enter an account to be deposited: "))

    if amount < 0:
        print("Invalid Amount")
        return 0
    else:
        return amount

def withdrawal(balance):
    amount = input("Enter amount to be withdrawn: ")

    if amount > balance:
        print("Insuffient funds")
        return 0
    elif amount < 0:
        print("Amount must be greater than 0")
        return 0
def main():
    balance = 0
    is_running = True

    while is_running:
        print("Banking Program")
        print("1. Show Balance")
        print("2. Deposit")
        print("3. Withdrawal")
        print("4.Exit")

        abdul = input("Enter Choice(1-4): ")

        if abdul == "1":
            show_balance(balance)
        elif abdul == "2":
            balance += deposit()
        elif abdul == "3":
            balance -= withdrawal(balance)
        elif abdul == "4":
            print("Thanks & have a nice day!")
        else:
            print("Invalid choice! Please choose option (1-4)")

if __name__=="__main__":
   main()            

