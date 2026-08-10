first_number = float(input("Enter the first number: "))
operator = input("Choose +, -, *, or /: ")
second_number = float(input("Enter the second number: "))

if operator == "+":
    result = first_number + second_number
elif operator == "-":
    result = first_number - second_number
elif operator == "*":
    result = first_number * second_number
elif operator == "/" and second_number != 0:
    result = first_number / second_number
elif operator == "/":
    result = "Cannot divide by zero"
else:
    result = "Unknown operator"

print("Result:", result)
