print("===== GOOGLE CLOUD AI HACKATHON =====")
print("WEEK 1 - BASELINE PERFORMANCE REPORT")

name = input("Enter your name: ")
department = input("Enter your department: ")

python_score = float(input("Enter Python Score: "))
logic_score = float(input("Enter Logic Score: "))
data_score = float(input("Enter Data Literacy Score: "))

total = python_score + logic_score + data_score
average = total / 3

print("\n===== BASELINE RESULTS =====")

print("Name:", name)
print("Department:", department)

print("Python Score:", python_score)
print("Logic Score:", logic_score)
print("Data Literacy Score:", data_score)

print("Total Score:", total)
print("Average Score:", round(average, 2))

if average >= 80:
    print("Performance: Excellent")
elif average >= 60:
    print("Performance: Good")
elif average >= 40:
    print("Performance: Average")
else:
    print("Performance: Needs Improvement")

print("\n===== SAVING BASELINE REPORT =====")

with open("baseline_report.txt", "w") as file:
    file.write("GOOGLE CLOUD AI HACKATHON\n")
    file.write("WEEK 1 BASELINE REPORT\n\n")
    file.write("Name: " + name + "\n")
    file.write("Department: " + department + "\n")
    file.write("Python Score: " + str(python_score) + "\n")
    file.write("Logic Score: " + str(logic_score) + "\n")
    file.write("Data Literacy Score: " + str(data_score) + "\n")
    file.write("Total Score: " + str(total) + "\n")
    file.write("Average Score: " + str(average) + "\n")

print("Baseline Report Saved Successfully!")
