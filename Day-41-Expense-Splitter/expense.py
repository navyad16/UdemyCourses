def add_expense(expenses,payers):
    payer=input("Enter payer name:")
    amount=float(input("Enter amount:"))
    description=input("Enter description:")

    expenses.append({
        "payer":payer,
        "amount":amount,
        "description":description
    })

    if payer not in payers:
        payers[payer]=0
        payers[payer]+=amount

    print(f"Expense: {description} added : {amount} by {payer}")

def calculate_splits(expenses,payers):
    total_amount=sum(expense['amount'] for expense in expenses)
    split_amount=total_amount/len(payers)
    balances={payer:0 for payer in payers}
    for payer in balances:
        balances[payer]=payers[payer]-split_amount
    return balances

def view_summary(expenses,payers):
    if not expenses:
        print("No expenses Recorded.")
    else:
        print("Expenses Recorded.")

    for expense in expenses:
        print(f"Payer: {expense['payer']}, Amount: {expense['amount']},Description:{expense['description']}")

    balances=calculate_splits(expenses,payers)
    print("\n FinalBalances")

    for payer,balance in balances.items():
        if balance>0:
            print(f"{payer} should receive {balance:.2f}")
        elif balance<0:
            print(f"{payer} owns {-balance:.2f}")
        else:
            print(f"{payer} is settled")


def main():
    expenses=[]
    payers={}

    while True:
        print("/n Expense splitter")
        print("1.Add Expenses")
        print("2.View Summary")
        print("3.Exit")

        choice=int(input("Enter your choice:"))

        if choice==1:
            add_expense(expenses,payers)
        elif choice==2:
            view_summary(expenses,payers)
        elif choice==3:
            print("Exiting")
            break
        else:
            print("Invalid choice")
        
if __name__=="__main__":
    main()        