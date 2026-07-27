# Program to find the number closest to 100 in a list

# Define your list of numbers
numbers = [45, 88, 115, 92, 103, 76, 150, 99]

# Target value to compare against
target = 100

# Find the number closest to the target using min() and a custom key
closest_number = min(numbers, key=lambda x: abs(x - target))

print(f"The list of numbers is: {numbers}")
print(f"The number closest to {target} is: {closest_number}")