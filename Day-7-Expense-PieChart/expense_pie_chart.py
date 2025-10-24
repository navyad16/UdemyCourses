import matplotlib.pyplot as plt

def main():
    expenses={}
    while True:
        expense_name=input("Enter the name if the expense (or 'done' to finish):")
        if expense_name=="done":
            break
        expense_amount=float(input(f"Enter the amount for {expense_name}:"))
        expenses[expense_name]=expense_amount
    plot_expenses(expenses)
def plot_expenses(expenses):
    lables=list(expenses.keys())
    values=list(expenses.values())

    plt.figure(figsize=(10,7))
    plt.pie(values,labels=lables,autopct="%1.1f%%",startangle=140)
    plt.axis("Equal")
    plt.title("Expenses Breakdown")
    plt.show()

if __name__=="__main__":
    main()