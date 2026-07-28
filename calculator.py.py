#simple calculator

num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))
operation = input("Enter operation (+, -, *, /): ")

result = 0

if operation == "+":
    result = (num1) + (num2)
    print(f"Addition of {num1} and {num2} is {result}")
elif operation == "-":
    result = (num1) - (num2)
    print(f"Subtraction of {num1} and {num2} is {result}")
elif operation == "*":
    result = (num1) * (num2)
    print(f"Multiplication of {num1} and {num2} is {result}")
elif operation == "/":
    result = (num1) / (num2)
    print(f"Division of {num1} and {num2} is {result}")
else:
    print("Invalid operation!")
