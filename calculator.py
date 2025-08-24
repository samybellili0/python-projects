print("welcom to calculator")

#numbers input
num1 = input("enter first number: ")
num2 = input("enter second number: ")

#choose your operator
print("1.add\n2.subtract\n3.multiply\n4.divide")
operator = input("enter operator: ")

#operation
if operator == "1":
    print(int(num1) + int(num2))
elif operator == "2":
    print(int(num1) - int(num2))
elif operator == "3":
    print(int(num1) * int(num2))
elif operator == "4":
    print(int(num1) / int(num2))
else:
    print("invalid operator")

