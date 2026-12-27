import sys
import platform
import datetime

print("===== PYTHON ENVIRONMENT CHECK =====")

print("Python Version:", sys.version)
print("Operating System:", platform.system())
print("Machine:", platform.machine())
print("Python Implementation:", platform.python_implementation())

print("\n===== BASIC PYTHON OPERATIONS =====")

numbers = [10, 20, 30, 40, 50]

print("Numbers:", numbers)
print("Total:", sum(numbers))
print("Maximum:", max(numbers))
print("Minimum:", min(numbers))
print("Average:", sum(numbers) / len(numbers))

print("\n===== DATE AND TIME =====")

current_date = datetime.datetime.now()

print("Current Date:", current_date.strftime("%d-%m-%Y"))
print("Current Time:", current_date.strftime("%H:%M:%S"))

print("\n===== ENVIRONMENT VERIFICATION =====")
print("Python Environment is Working Successfully!")
print("Google Cloud AI Hackathon - Day 2 Completed!")
