# Take a year as input and check whether it is a leap year or not.

year = int(input("Enter Year : "))

if (year % 4 == 0 and year % 100 != 0) or year % 400 == 0  :
    `print("Leap Year") 
    
else:
    print("Not a Leap Year")