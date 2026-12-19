# Name: Ujjwal Kumar
# Roll Number: RU-25-11554
# Unit: 1 | Question: 1.1

import math

while True:
    print("\n1. Prime factors and prime check")
    print("2. Armstrong and palindrome check")
    print("3. GCD and LCM")
    print("4. Numeric pyramid")
    print("5. Future option")
    print("0. Exit")
    choice = input("Enter choice: ")

    if not choice.isdigit():
        print("Invalid choice. Try again.")
        continue

    choice = int(choice)

    if choice == 0:
        break
    elif choice == 1:
        n = int(input("Enter a positive integer: "))
        if n < 2:
            print("No prime factors.")
        else:
            factors, temp, divisor = [], n, 2
            while divisor <= temp:
                if temp % divisor == 0:
                    factors.append(divisor)
                    temp //= divisor
                else:
                    divisor += 1
            print("Prime factors:", factors)
            print("Prime number:", len(factors) == 1 and factors[0] == n)
    elif choice == 2:
        n = int(input("Enter a number: "))
        s = str(n)
        armstrong = sum(int(d) ** len(s) for d in s) == n if n >= 0 else False
        print("Armstrong:", armstrong)
        print("Palindrome:", s == s[::-1])
    elif choice == 3:
        a, b = int(input("First number: ")), int(input("Second number: "))
        gcd = math.gcd(a, b)
        lcm = abs(a * b) // gcd if gcd else 0
        print("GCD:", gcd, "LCM:", lcm)
    elif choice == 4:
        rows = int(input("Number of rows: "))
        for i in range(1, rows + 1):
            print(" ".join(str(j) for j in range(1, i + 1)))
    elif choice == 5:
        pass
    else:
        print("Invalid choice.")
