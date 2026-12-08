print("Student Marksheet")
student_name = input("Enter The Name of Student : ")

if not student_name.isalpha():
    print("Invalid Student Name")
else:
    print(f"Name : {student_name}")
    student_roll_no = input("Enter The Roll Number of Student : ")
    print(f"Roll Number : {student_roll_no}")


marks= []

science = int(input("Enter The Marks of Science Subject :"))
marks.append(science)

maths = int(input("Enter The Marks of Maths Subject :"))
marks.append(maths)

hindi = int(input("Enter The Marks of Hindi Subject :"))
marks.append(hindi)

english = int(input("Enter The Marks of English Subject :"))
marks.append(english)

history = int(input("Enter The Marks of History Subject :"))
marks.append(history)



valid = True
total = 0

for mark in marks:
    if mark < 0 or mark > 100:
        print("Invalid Range of Mark") 
        valid= False
        break
    total += mark
    
if valid:
    percentage = (total/500)*100
    
    if any(mark < 33 for mark in marks):
        print(f"Student is Failed : Percentage is {percentage:.2f}")
        
    else:
        if percentage >= 90:
            print(f"Grade A : Percentage is {percentage:.2f}")
        elif percentage >= 75 and percentage < 90:
            print(f"Grade B : Percentage is {percentage:.2f}")   
        elif percentage >= 60 and percentage < 75:
            print(f"Grade C : Percentage is {percentage:.2f}")   
        elif percentage >= 45 and percentage < 60:
            print(f"Grade D : Percentage is {percentage:.2f}")   
        elif percentage >= 30 and percentage < 45:
            print(f"Grade E : Percentage is {percentage:.2f}") 
        else:
            print(f"Grade of student is F : Percentage is {percentage:.2f}") 




  



    
    