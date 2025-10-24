def calculate_tip(bill_amount,tip_percentage):
    return bill_amount*(tip_percentage/100)

def main():
    print("Welcome to Tip Calculator")
    try:
        bill_amount=float(input("Enter the bill amount :  $"))
        tip_percentage=float(input("Enter the tip percentage:"))

        tip_amount=calculate_tip(bill_amount,tip_percentage)
        total_amount=bill_amount+tip_amount

        print("Bill Amount:$",bill_amount)
        print("Tip Percentage:",tip_percentage)
        print("Tip Amount:$",tip_amount)
        print("Total Amount:$",total_amount)
    
    except ValueError:
        print("Invalid input.Please enter a numeric value")

if __name__=="__main__":
    main()