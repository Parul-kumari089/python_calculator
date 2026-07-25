from operation import *

while True:

    print("\n" + "=" * 40)
    print("        PYTHON CALCULATOR")
    print("=" * 40)

    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. Modulus")
    print("6. Power")
    print("7. Exit")

    choice = input("Enter your choice: ")

    if choice == "7":
        print("\nThank you for using Python Calculator!")
        break

    if choice not in ["1", "2", "3", "4", "5", "6"]:
        print("Invalid choice.")
        continue

    try:
        num1 = float(input("Enter first number: "))
        num2 = float(input("Enter second number: "))

    except ValueError:
        print("Please enter valid numbers.")
        continue

    if choice == "1":
        result = add(num1, num2)

    elif choice == "2":
        result = subtract(num1, num2)

    elif choice == "3":
        result = multiply(num1, num2)

    elif choice == "4":
        result = divide(num1, num2)

    elif choice == "5":
        result = modulus(num1, num2)

    elif choice == "6":
        result = power(num1, num2)

    print("\nResult =", result)