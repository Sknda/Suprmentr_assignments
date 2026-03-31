
# Taking inputs
name = input("Enter your name: ")
age = int(input("Enter your age: "))
hobby = input("Enter your hobby: ")

# Categorizing age using conditionals
if age < 13:
    category = "Child"
elif age < 20:
    category = "Teenager"
elif age < 60:
    category = "Adult"
else:
    category = "Senior Citizen"

# Printing personalized message
print(f"Hello {name}!")
print(f"You are categorized as: {category}.")
print(f"It's great that you enjoy {hobby}!")
print("Keep learning and growing every day!")