# Q3: Main program using the mymath module

import mymath

while True:
    print("\n----- MATHEMATICAL OPERATIONS -----")
    print("1. Find Factorial\n2. Check Prime Number\n3. Reverse a Number\n4. Exit")
    choice = input("Enter your choice (1-4): ")

    if choice == "4":
        print("Exiting program. Thank you!")
        break
    elif choice in ("1", "2", "3"):
        try:
            number = int(input("Enter an integer: "))
        except ValueError:
            print("Please enter a valid integer.")
            continue

        if choice == "1":
            print("Factorial:", mymath.factorial(number))
        elif choice == "2":
            if mymath.is_prime(number):
                print(number, "is a prime number.")
            else:
                print(number, "is not a prime number.")
        else:
            print("Reversed number:", mymath.reverse_number(number))
    else:
        print("Invalid choice. Please select from 1 to 4.")
