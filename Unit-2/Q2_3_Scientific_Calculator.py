
# Name: Riya Rani
# Roll No: RU-25-11190
# Unit: 2
# Question: 2.3

import math

history = []

class NegativeSqrtError(Exception):
    pass

while True:
    print("\n--- SCIENTIFIC CALCULATOR ---")
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. Power")
    print("6. Square Root")
    print("7. Logarithm")
    print("8. Sine")
    print("9. Show History")
    print("10. Exit")

    try:
        ch = int(input("Enter choice: "))

        if ch == 10:
            break

        if ch == 9:
            print(history)
            continue

        if ch not in range(1, 9):
            raise ValueError("Invalid choice")

        a = float(input("Enter first number: "))

        if ch in [1, 2, 3, 4, 5]:
            b = float(input("Enter second number: "))

        if ch == 1:
            result = a + b
        elif ch == 2:
            result = a - b
        elif ch == 3:
            result = a * b
        elif ch == 4:
            result = a / b
        elif ch == 5:
            result = a ** b
        elif ch == 6:
            if a < 0:
                raise NegativeSqrtError("Negative square root")
            result = math.sqrt(a)
        elif ch == 7:
            result = math.log(a)
        elif ch == 8:
            result = math.sin(math.radians(a))

    except ZeroDivisionError:
        print("Cannot divide by zero")

    except NegativeSqrtError as e:
        print(e)

    except ValueError as e:
        print("Invalid input:", e)

    except OverflowError:
        print("Number is too large")

    else:
        print("Result:", result)
        history.append(result)

    finally:
        print("Calculation attempt completed")

print("Calculation History:", history)
