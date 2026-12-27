print("===== PYTHON BASELINE ASSESSMENT =====")

name = input("Enter your name: ")
department = input("Enter your department: ")

print("\n===== BASIC CALCULATOR =====")

a = float(input("Enter first number: "))
b = float(input("Enter second number: "))

print("Addition:", a + b)
print("Subtraction:", a - b)
print("Multiplication:", a * b)

if b != 0:
    print("Division:", a / b)
else:
    print("Division is not possible")

print("\n===== NUMBER CHECKING =====")

num = int(input("Enter a number: "))

if num > 0:
    print("The number is Positive")
elif num < 0:
    print("The number is Negative")
else:
    print("The number is Zero")

print("\n===== EVEN OR ODD =====")

if num % 2 == 0:
    print("The number is Even")
else:
    print("The number is Odd")

print("\n===== STUDENT DETAILS =====")
print("Name:", name)
print("Department:", department)

print("\nBaseline Assessment Completed!")
