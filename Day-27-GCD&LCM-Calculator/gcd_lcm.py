import math

def calculate_gcd(a,b):
    return math.gcd(a,b)

def calculate_lcm(a,b):
    return abs(a*b)//math.gcd(a,b)

def main():
    print("GCD LCM CALCULATOR")
    try:
        num1=int(input("Enter the first number:"))
        num2=int(input("Enter the second number:"))

        gcd=calculate_gcd(num1,num2)
        lcm=calculate_lcm(num1,num2)

        print("The GCD is:",gcd)
        print("The LCM is:",lcm)

    except ValueError:
        print("Please enter valid integers.")

if __name__=="__main__":
    main()