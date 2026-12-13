
# MY FIRST PYTHON CALCULATOR

print("==========================")
print("     MY CALCULATOR")
print("==========================")

number1 = float(input("Enter first number: "))
number2 = float(input("Enter second number: "))

print("\nChoose an operation:")
print("1. Addition (+)")
print("2. Subtraction (-)")
print("3. Multiplication (*)")
print("4. Division (/)")

choice = input("Enter your choice (1-4): ")

if choice == "1":
    result = number1 + number2
    print("Answer:", result)

elif choice == "2":
    result = number1 - number2
    print("Answer:", result)

elif choice == "3":
    result = number1 * number2
    print("Answer:", result)

elif choice == "4":
    if number2 != 0:
        result = number1 / number2
        print("Answer:", result)
    else:
        print("Error: Cannot divide by zero!")

else:
    print("Invalid choice!")

print("==========================")
print("Thank you for using my calculator!")
