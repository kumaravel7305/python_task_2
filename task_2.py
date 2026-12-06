num = int(input("Enter a number: "))

if num > 0:
    print("Positive Number")
elif num < 0:
    print("Negative Number")
else:
    print("Zero")


num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))

op = input("Enter operator (+, -, *, /): ")

match op:
    case "+":
        print("Addition =", num1 + num2)

    case "-":
        print("Subtraction =", num1 - num2)

    case "*":
        print("Multiplication =", num1 * num2)

    case "/":
        print("Division =", num1 / num2)

    case _:
        print("Invalid Operator")
