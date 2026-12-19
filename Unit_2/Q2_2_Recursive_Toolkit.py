# Name: Ujjwal Kumar
# Roll Number: RU-25-11554
# Unit: 2 | Question: 2.2

operations = 0

def factorial(n):
    global operations
    operations += 1
    return 1 if n <= 1 else n * factorial(n - 1)

def fibonacci(n):
    global operations
    operations += 1
    if n <= 1:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)

def recursive_sum(values):
    global operations
    operations += 1
    return 0 if not values else values[0] + recursive_sum(values[1:])

def greet(name="Student", message="Welcome"):
    return f"{message}, {name}!"

def square_all(values):
    return list(map(lambda x: x * x, filter(lambda x: x >= 0, values)))

while True:
    print("\n1.Factorial 2.Fibonacci 3.List sum 4.Data pipeline 5.Greeting 0.Exit")
    choice = input("Choice: ")
    if choice == "0":
        break
    try:
        if choice == "1":
            print("Factorial:", factorial(int(input("n: "))))
        elif choice == "2":
            n = int(input("Number of terms: "))
            print("Fibonacci:", [fibonacci(i) for i in range(n)])
        elif choice == "3":
            nums = list(map(int, input("Enter numbers separated by spaces: ").split()))
            print("Sum:", recursive_sum(nums))
        elif choice == "4":
            nums = list(map(int, input("Enter numbers separated by spaces: ").split()))
            clean = list(filter(lambda x: x >= 0, nums))
            evens = list(filter(lambda x: x % 2 == 0, clean))
            print("Cleaned:", clean, "Evens:", evens, "Squared:", square_all(nums))
        elif choice == "5":
            print(greet(name=input("Name: "), message="Hello"))
        else:
            print("Invalid choice.")
    except ValueError:
        print("Please enter valid numeric input.")
print("Total recursive operations:", operations)
