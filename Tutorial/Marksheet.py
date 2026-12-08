# Take Marks of student as input calculate the percentage and print the grade of student based on percentage.


marks = []

science = int(input("Enter The Marks of Science Subject :"))
marks.append(science)

maths = int(input("Enter The Marks of Maths Subject :"))
marks.append(maths)

hindi = int(input("Enter The Marks of Hindi Subject :"))
marks.append(hindi)

english = int(input("Enter The Marks of English Subject :"))
marks.append(english)

History = int(input("Enter The Marks of History Subject :"))
marks.append(History)

valid = True

total = 0
for mark in marks:
    if mark < 0 or mark > 100:
        print("Invalid Range of Mark")
        valid = False
        break
    total += mark
    
percentage = (total/500)*100

if percentage >= 90:
    print(f"Grade A : Percentage is {percentage}")
elif percentage >= 75 and percentage < 90:
    print(f"Grade B : Percentage is {percentage}")   
elif percentage >= 60 and percentage < 75:
    print(f"Grade C : Percentage is {percentage}")   
elif percentage >= 45 and percentage < 60:
    print(f"Grade D : Percentage is {percentage}")   
elif percentage >= 30 and percentage < 45:
    print(f"Grade E : Percentage is {percentage}") 
else:
    print(f"Grade of student is F : Percentage is {percentage}")  
    
    
    

