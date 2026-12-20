# Name: Riya Rani
# Roll No: RU-25-11190
# Unit: 2
# Question: 2.2

operations = 0

def factorial(n):
    global operations
    operations += 1
    if n <= 1:
        return 1
    return n * factorial(n - 1)

def fibonacci(n):
    global operations
    operations += 1
    if n <= 1:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)

def list_sum(items):
    if not items:
        return 0
    return items[0] + list_sum(items[1:])

def binary_search(arr, target, low=0, high=None):
    if high is None:
        high = len(arr) - 1
    if low > high:
        return -1

    mid = (low + high) // 2

    if arr[mid] == target:
        return mid
    elif target < arr[mid]:
        return binary_search(arr, target, low, mid - 1)
    return binary_search(arr, target, mid + 1, high)

def greet(name="Student"):
    return "Hello " + name

def add(a, b):
    return a + b

while True:
    print("\n1. Fibonacci")
    print("2. Factorial")
    print("3. List Sum")
    print("4. Binary Search")
    print("5. Data Pipeline")
    print("6. Exit")

    ch = int(input("Enter choice: "))

    if ch == 1:
        n = int(input("Enter n: "))
        print([fibonacci(i) for i in range(n)])

    elif ch == 2:
        n = int(input("Enter number: "))
        print("Factorial:", factorial(n))

    elif ch == 3:
        arr = list(map(int, input("Enter numbers: ").split()))
        print("Sum:", list_sum(arr))

    elif ch == 4:
        arr = sorted(map(int, input("Enter sorted numbers: ").split()))
        target = int(input("Enter search value: "))
        print("Index:", binary_search(arr, target))

    elif ch == 5:
        arr = list(map(int, input("Enter numbers: ").split()))
        clean = list(filter(lambda x: x >= 0, arr))
        even = list(filter(lambda x: x % 2 == 0, clean))
        result = list(map(lambda x: x ** 2 * 0.9, even))

        print("Cleaned:", clean)
        print("Even numbers:", even)
        print("Discounted squared values:", result)

    elif ch == 6:
        break

    else:
        print("Invalid choice")

print(greet())
print("Addition:", add(a=10, b=20))
print("Total recursive operations:", operations)
