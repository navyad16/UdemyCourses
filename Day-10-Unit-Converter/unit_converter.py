# Unit Converter:Length,Weight,Temperature
def inches_to_cm(inches):
    return inches *2.54

def cm_to_inches(cm):
    return cm/2.54

def pounds_to_kg(pounds):
    return pounds*0.453592

def kg_to_pounds(kg):
    return kg/0.453592

def fahrenheit_to_celsius(fahrenheit):
    return (fahrenheit-32)*5.0/9.0

def celsius_to_fahrenheit(celsius):
    return (celsius*9.0/5.0)

def unit_converter():
    print("Unit Converter")
    print("---------------------")
    print("1.Length")
    print("2.Weigth")
    print("3.Temperature")

    choice=int(input("Enter your choice(1/2/3):"))
    if choice==1:
        print("Length Conversion")
        print("a.Inches to Centimeter")
        print("b.Centimeter to Inches")
        sub_choice=int(input("Enter your choice (a/b):"))
        if sub_choice=="a":
            inches=float(input("Enter value in inches:"))
            print(inches,"inches is",inches_to_cm(inches),"cm")
        elif sub_choice=="b":
            cm=float(input("Enter value in cms:"))
            print(cm,"cm is",cm_to_inches(cm),"inches")
        else:
            print("Invalid choice.")
    elif choice==2:
        print("Weigth Conversion")
        print("a.Pounds to Kilograms")
        print("b.Kilograms to Pounds")
        sub_choice=int(input("Enter your choice (a/b):"))
        if sub_choice=="a":
            pounds=float(input("Enter value in pounds:"))
            print(pounds,"pounds is",pounds_to_kg(pounds),"kg")
        elif sub_choice=="b":
            kg=float(input("Enter value in kgs:"))
            print(kg,"kg is",kg_to_pounds(kg),"pounds")
        else:
            print("Invalid choice.")
    
    elif choice==3:
        print("Temperature Conversion")
        print("a.Fahrenheit to Celsius")
        print("b.Celsius to Fahrenheit")
        sub_choice=int(input("Enter your choice (a/b):"))
        if sub_choice=="a":
            fahrenheit=float(input("Enter value in fahrenheit:"))
            print(fahrenheit,"F is",fahrenheit_to_celsius(fahrenheit),"C")
        elif sub_choice=="b":
            celsius=float(input("Enter value in kgs:"))
            print(celsius,"C is",celsius_to_fahrenheit(celsius),"F")
        else:
            print("Invalid choice.")

unit_converter()