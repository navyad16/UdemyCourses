from datetime import datetime

def get_date_input(prompt):
    while True:
        date_str=input(prompt)
        try:
            date_obj=datetime.strptime(date_str,"%Y-%m-%d")
            return date_obj
        except ValueError:
            print("Invalid Error.Please enter in YYYY-MM-DD format")

def calculate_days_bw_dates(date1,date2):
    delta=date2-date1
    return abs(delta.days)

def main():
    print("\n DAYS BETWEEN DATES")
    date1=get_date_input("Enter the first date(YYYY-MM-DD):")
    date2=get_date_input("Enter the second date(YYYY-MM-DD):")

    days_between=calculate_days_bw_dates(date1,date2)
    print(f"The number of days between {date1.date()} and {date2.date()} is {days_between} days.")

if __name__=="__main__":
    main()