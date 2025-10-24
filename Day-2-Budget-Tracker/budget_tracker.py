def main():
    print("-------------------BUDGET TRACKER-------------")
    income=float((input("Enter your total income:")))
    expenses={}

    while True:
        expense_name=input("Enter your expense name (or 'done' to finish):")
        if expense_name.lower()=="done":
            break

        expense_amount=float(input(f"Enter the amount for {expense_name}:"))
        expenses[expense_name]=expense_amount

    total_expenses=sum(expenses.values())
    surplus_or_dificit=income-total_expenses

    print("\nBudget Summary")
    print("-----------------------------")
    print("total_income:$"+str(round(income,2)))
    print("total_expenses:$"+str(round(total_expenses,2)))

    print("\nExpense breakdown")
    for name,amount in expenses.items():
        print(f" {name}:${amount:.2f}")
        
    print(f"\nSurplus/Deficit: ${surplus_or_dificit:.2f}")

if __name__=="__main__":
    main()