import math

def rectangle_area(length,width):
    return length * width

def rectangle_perimeter(length,width):
    return 2*(length+width)

def square_area(side):
    return side*side

def square_perimeter(side):
    return 4*side

def circle_area(radius):
    return math.pi *radius*radius

def circle_perimeter(radius):
    return 2*math.pi*radius

def triangle_area(a,b,c):
    s=(a+b+c)/2
    return math.sqrt(s*(s-a)*(s-b)*(s-c))

def triangle_perimeter(a,b,c):
    return a+b+c

def main():
    while True:
        print("\n AREA AND PERIMETER CALCULATOR")
        print("1.RECTANGLE")
        print("2.SQUARE")
        print("3.CIRCLE")
        print("4.TRIANGLE")
        print("5.EXIT")

        choice=int(input("Enter your choice:"))
        if choice==1:
            length=float(input("Enter the length:"))
            width=float(input("Enter the width:"))
            print("Area:",rectangle_area(length,width))
            print("Perimeter:",rectangle_perimeter(length,width))

        elif choice==2:
            side=float(input("Enter the side:"))
            print("Area:",square_area(side))
            print("Perimeter:",square_perimeter(side))

        elif choice==3:
            radius=float(input("Enter the radius:"))
            print("Area:",circle_area(radius))
            print("Perimeter:",circle_perimeter(radius))

        elif choice==4:
            a=float(input("Enter the side a:"))
            b=float(input("Enter the side b:"))
            c=float(input("Enter the side c:"))
            print("Area:",triangle_area(a,b,c))
            print("Perimeter:",triangle_perimeter(a,b,c))

        elif choice==5:
            print("Exiting the calculator---")
            break

        else:
            print("Invalid choice")
            
if __name__=="__main__":
    main()