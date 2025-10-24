class BankAccount:
    def __init__(self,balance=0):
        self.balance=balance

    def deposit(self,amount):
        if amount>0:
            self.balance+=amount
            print(f"Deposite amount: {amount},New Balance: {self.balance}")
        else:
            print("Invalid deposit amount.Please enter a positive number.")

    def withdraw(self,amount):
        if amount>0:
            self.balance-=amount
            print(f"Withdraw amount:{amount},New Balance: {self.balance}")
        else:
            print("Invalid withdrawl amount or Insufficient balance")

    def get_balance(self):
        print("Current Balace:",self.balance)
        

def main():
    initial_bal=float(input("Enter initial balance:"))
    acc=BankAccount(initial_bal)
    while True:
        print("\n Choose an option:")
        print("1.Deposit")
        print("2.Withdraw")
        print("3.Get Balance")
        print("4.Exit")

        ch=int(input("Enter your choice:"))
        if ch==1:
            amount=float(input("Enter amount to be deposited:" ))
            acc.deposit(amount)
        elif ch==2:
            amount=float(input("Enter amount to be withdrawn:"))
            acc.withdraw(amount)

        elif ch==3:
            acc.get_balance()
        elif ch==4:
            print("Exiting-------")
            break
        else:
            print("Invalid choice.Please try again.")

if __name__=="__main__":
    main()