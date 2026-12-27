print("===== PYTHON LOGIC PRACTICE =====")

print("\n1. EVEN OR ODD")
num = int(input("Enter a number: "))

if num % 2 == 0:
    print("Even Number")
else:
    print("Odd Number")

print("\n2. LARGEST OF THREE NUMBERS")

a = int(input("Enter A: "))
b = int(input("Enter B: "))
c = int(input("Enter C: "))

if a >= b and a >= c:
    print("Largest Number:", a)
elif b >= a and b >= c:
    print("Largest Number:", b)
else:
    print("Largest Number:", c)

print("\n3. MULTIPLICATION TABLE")

n = int(input("Enter a number: "))

for i in range(1, 11):
    print(n, "x", i, "=", n * i)

print("\n4. SUM OF NATURAL NUMBERS")

limit = int(input("Enter the limit: "))
total = 0

for i in range(1, limit + 1):
    total += i

print("Sum:", total)

print("\n5. FACTORIAL CALCULATION")

number = int(input("Enter a number: "))
factorial = 1

for i in range(1, number + 1):
    factorial *= i

print("Factorial:", factorial)

print("\nAll Five Exercises Completed!")
