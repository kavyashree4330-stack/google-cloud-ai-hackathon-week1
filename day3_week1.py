print("===== STUDENT INFORMATION SYSTEM =====")

name = input("Enter Student Name: ")
roll_no = int(input("Enter Roll Number: "))
department = input("Enter Department: ")
age = int(input("Enter Age: "))

mark1 = float(input("Enter Mark 1: "))
mark2 = float(input("Enter Mark 2: "))
mark3 = float(input("Enter Mark 3: "))

total = mark1 + mark2 + mark3
average = total / 3

print("\n===== STUDENT REPORT =====")

print("Student Name:", name)
print("Roll Number:", roll_no)
print("Department:", department)
print("Age:", age)

print("\n===== MARK DETAILS =====")

print("Mark 1:", mark1)
print("Mark 2:", mark2)
print("Mark 3:", mark3)

print("Total Marks:", total)
print("Average Marks:", round(average, 2))

if average >= 90:
    print("Grade: A")
elif average >= 75:
    print("Grade: B")
elif average >= 50:
    print("Grade: C")
else:
    print("Grade: Fail")

print("\nStudent Report Generated Successfully!")
