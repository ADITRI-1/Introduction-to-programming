def zeller_congruence(day, month, year):
    if month < 3:
        month += 12
        year -= 1
    q = day
    m = month
    K = year % 100  
    J = year // 100  
    h = (q + (13 * (m + 1)) // 5 + K + (K // 4) + (J // 4) - 2 * J) % 7
    h = (h+5) % 7  
    return h

def get_days_in_month(year, month):
    if month == "January" or month==1:
        months=1
        days= 31
    elif month == "February"or month==2:
        days= 29 if is_leap_year(year) else 28
        months=2
    elif month == "March"or month==3:
        days= 31
        months=3
    elif month == "April"or month==4:
        days = 30
        months= 4
    elif month == "May"or month==5:
        months=5
        days= 31
    elif month == "June"or month==6:
        days=30
        months=6
    elif month == "July"or month==7:
        months=7
        days= 31
    elif month == "August"or month==8:
        days= 31
        months=8
    elif month == "September"or month==9:
        days= 30
        months=9
    elif month == "October"or month==10:
        days= 31
        months=10
    elif month == "November"or month==11:
        days=30
        months=11
    elif month == "December"or month==12:
        days=31
        months=12
    else:
        return ("Invalid month name")
    return days,months
    
def is_leap_year(year): 
    return abs(year) % 4 == 0

def display_month(year, month,days_in_month):
    print("Mon Tue Wed Thu Fri Sat Sun")
    first_day=zeller_congruence(1,month,year)
    days = [str(day).rjust(3) for day in range(1, days_in_month + 1)]

    print("    " * first_day, end='')

    for day in days:
        print(day, end=' ')
        if (first_day + int(day)) % 7 == 0:
            print() 

    print()

month, year_str, _ = input("Enter a month and year in BC (e.g., 'March 44 BC'): ").strip().split()
year=-int(year_str)+1
days,month=get_days_in_month(year,month.capitalize())
while True:
    days,month=get_days_in_month(year,month)
    display_month(year,month,days)
    cmd=input("Type 'next', 'previous', or 'exit': ").strip().lower()
    if cmd == 'next':
        month += 1
        if month > 12:
            month = 1
            year -= 1
    elif cmd == 'previous':
        month -= 1
        if month < 1:
            month = 12
            year += 1
    elif cmd == 'exit':
        break
    else:
        print("Invalid command. Please type 'next', 'previous', or 'exit'.")
