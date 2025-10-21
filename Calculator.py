# Simple Python Calculator

print("=== Simple Calculator ===")

# Get user input
num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))

print("\nChoose operation:")
print("1. Add (+)")
print("2. Subtract (-)")
print("3. Multiply (*)")
print("4. Divide (/)")

choice = input("Enter choice (1/2/3/4): ")

# Perform operation based on choice
if choice == '1':
    print(f"The result is: {num1 + num2}")
elif choice == '2':
    print(f"The result is: {num1 - num2}")
elif choice == '3':
    print(f"The result is: {num1 * num2}")
elif choice == '4':
    if num2 == 0:
        print("Error: Cannot divide by zero!")
    else:
        print(f"The result is: {num1 / num2}")
else:
    print("Invalid choice! Please select 1, 2, 3, or 4.")