def calculate_simple_interest(principal,rate,time):
    return (principal*rate*time)/100

def calculate_compound_interest(principal,rate,time,n=1):
    amount=principal*(1+(rate/(n*100)))**(n*100)
    return amount-principal

def main():
    print("INTEREST CALCULATOR")
    principal=float(input("Enter the principal amount:"))
    rate=float(input("Enter the rate of interest:"))
    time=float(input("Enter the time in years:"))

    simple_interest=calculate_simple_interest(principal,rate,time)
    compound_interest=calculate_compound_interest(principal,rate,time)

    print("Simple Interest:",simple_interest)
    print("Compound Interest:",compound_interest)


if __name__=="__main__":
    main()