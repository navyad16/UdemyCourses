from datetime import datetime

def calculate_age(birthdate):
    today=datetime.today()
    age=today.year-birthdate.year

    if today.month<birthdate.month or (today.month==birthdate.month and today.day<birthdate.day):
        age-=1
    return age

def main():
    birthdate_str=input("Enter your birthdate (YYYY-MM-DD):")
    try:
        birthdate = datetime.strptime(birthdate_str, "%Y-%m-%d")

        age=calculate_age(birthdate)
        print(f"Your are {age} years old")
    except ValueError:
        print("Invalid date format! Please enter birthdate is YYYY-MM-DD format ")

if __name__=="__main__":
    main()