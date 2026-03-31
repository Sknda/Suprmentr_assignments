students = {}

for i in range(5):
    print(f"\nEnter details for Student {i+1}")
    name = input("Name: ")
    marks = float(input("Marks: "))
    
    students[name] = marks

# Calculate class average
total_marks = sum(students.values())
average = total_marks / len(students)

# Find topper
topper = max(students, key=students.get)
top_marks = students[topper]

# Function to assign grade
def assign_grade(marks):
    if marks >= 90:
        return "A"
    elif marks >= 75:
        return "B"
    elif marks >= 60:
        return "C"
    elif marks >= 40:
        return "D"
    else:
        return "Fail"

# Display Results
print("\n----- Student Report -----")
for name, marks in students.items():
    grade = assign_grade(marks)
    print(f"{name} - Marks: {marks}, Grade: {grade}")

print("\nClass Average:", round(average, 2))
print("Topper:", topper, "with", top_marks, "marks")