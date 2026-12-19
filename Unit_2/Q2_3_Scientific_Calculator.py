# Name: Ujjwal Kumar
# Roll Number: RU-25-11554
# Unit: 2 | Question: 2.3

import math

class NegativeSqrtError(Exception):
    pass

history = []

while True:
    print("\n1.Add 2.Subtract 3.Multiply 4.Divide 5.Power 6.Sqrt 7.Log 8.Sin 0.Exit")
    choice = input("Choice: ")
    if choice == "0":
        break
    try:
        if choice in ("1", "2", "3", "4", "5"):
            a, b = float(input("First number: ")), float(input("Second number: "))
            if choice == "1": result = a + b
            elif choice == "2": result = a - b
            elif choice == "3": result = a * b
            elif choice == "4": result = a / b
            else: result = a ** b
        elif choice == "6":
            a = float(input("Number: "))
            if a < 0:
                raise NegativeSqrtError("Cannot calculate square root of a negative number.")
            result = math.sqrt(a)
        elif choice == "7":
            a = float(input("Number: "))
            result = math.log(a)
        elif choice == "8":
            a = float(input("Angle in degrees: "))
            result = math.sin(math.radians(a))
        else:
            print("Invalid choice.")
            continue
        history.append(result)
    except ValueError:
        print("Error: enter valid numbers.")
    except ZeroDivisionError:
        print("Error: division by zero.")
    except OverflowError:
        print("Error: result is too large.")
    except (NegativeSqrtError, ValueError) as error:
        print("Error:", error)
    else:
        print("Result:", result)
    finally:
        print("Calculation attempt completed.")
print("Valid calculation history:", history)
