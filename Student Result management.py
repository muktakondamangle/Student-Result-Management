name = input("Enter student name:")
roll_no =int(input("Enter Roll no:"))

marks1 = int(input("Emter the python marks:"))
marks2 =int(input("Enter the java marks:"))
marks3 = int(input("Emter the c marks:"))
marks4 =int(input("Enter the c# marks:"))
marks5 =int(input("Enter the php marks:"))

total = marks1+marks2+marks3+marks4+marks5
percentage = total/500 *100

if marks1>=40 and marks2>=40 and marks3>=40 and marks4>=40 and marks5>=40:
    print("pass")
else:
    print("fail")    

if percentage>=90:
    grade = "A+"

elif percentage>=80:
    grade ="A"

elif percentage>=70:
    grade ="B"

elif percentage>=60:
    grade="c"

elif percentage>=40:
    grade ="d"

else:
    grade ="f"    


print("=========================================")

print("STUDENT MARKS SHEET")

print("==========================================")


print("Name:",name)
print("Roll.N0:",roll_no)

print("Python:",marks1)
print("Java:",marks2)
print("c:",marks3)
print("c#:",marks4)
print("php:",marks5)


print("Total:",total)
print("percentage:",percentage)
print("Grade:",grade)


print("===========================================")