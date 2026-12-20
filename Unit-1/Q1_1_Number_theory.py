# Name: Riya Rani
# Roll No: RU-25-11190
# Unit: 1
# Question: 1.1
# Program: Menu-Driven Number Theory

import math

while True:
    print("\n--- NUMBER THEORY MENU ---")
    print("1. Prime Check and Prime Factors")
    print("2. Armstrong and Palindrome")
    print("3. GCD and LCM")
    print("4. Numeric Pyramid")
    print("5. Exit")

    try:
        choice = int(input("Enter your choice: "))
    except ValueError:
        print("Invalid input! Enter a number.")
        continue

    if choice == 1:
        n = int(input("Enter a number: "))

        if n > 1:
            prime = True
            for i in range(2, n):
                if n % i == 0:
                    prime = False
                    break

            print("Prime Number" if prime else "Not Prime")

        else:
            print("Not Prime")

        factors = []
        for i in range(1, abs(n) + 1):
            if n != 0 and n % i == 0:
                factors.append(i)

        print("Prime factors:")
        for i in range(2, abs(n) + 1):
            while n != 0 and abs(n) % i == 0:
                print(i, end=" ")
                n = abs(n) // i
        print()

    elif choice == 2:
        n = int(input("Enter a number: "))
        s = str(n)

        total = sum(int(digit) ** len(s) for digit in s)
        print("Armstrong" if total == n else "Not Armstrong")
        print("Palindrome" if s == s[::-1] else "Not Palindrome")

    elif choice == 3:
        a = int(input("Enter first number: "))
        b = int(input("Enter second number: "))

        gcd = math.gcd(a, b)
        lcm = abs(a * b) // gcd if gcd != 0 else 0

        print("GCD:", gcd)
        print("LCM:", lcm)

    elif choice == 4:
        rows = int(input("Enter number of rows: "))

        for i in range(1, rows + 1):
            for j in range(1, i + 1):
                print(j, end=" ")
            print()

    elif choice == 5:
        print("Program ended.")
        break

    else:
        pass
        print("Invalid choice. Try again.")
