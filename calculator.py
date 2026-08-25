a = int(input("enter first number : "))
op = input("enter an operator :")
b = int(input("enter second number :"))


if op == '+':
    print(f"{a} + {b} = {a + b}")
elif op == '-':
    print(f"{a} - {b} = {a - b}")
elif op == '*':
    print(f"{a} * {b} = {a * b}")
elif op == '/':
    print(f"{a} / {b} = {a / b}")
elif op == '%':
    print(f"{a} % {b} = {a % b}")
else:
    print("Invalid operator!!")