# noun1 = str(input("Enter a noun: "))
# adjective1 = str(input("Enter an adjective: "))
# verb1 = str(input("Enter a verb: "))
# adjective2 = str(input("Enter another adjective: "))
# noun2 = str(input("Enter another noun: "))
# print(f"today I went to a {adjective1} {noun2}, where I met my team mate {noun1}.")
# print(f"We presented {adjective2} projects")
# print(f"After the presentation, we decided to {verb1} together.")

#Conditional Statements
# #if statement


# Age= int(input("Enter your age: "))

# if Age >= 100:
#     print("You are too old to vote.")
# elif Age >= 18:
#     print("You are eligible to vote.")
# elif Age <= 0:
#     print("You are not born yet.")
# else:
#     print("You are not eligible to vote.")

#Comparison Operator "=="
# Food= input("Enter your favorite food (Y/N): ")
# if Food == "Y":
#     print("Here your food Sir.")
# else:
#     print("Sorry, we can't serve you food.")

# #python Calculator
# Operator= input("Enter an operator (+, -, *, /): ")
# num1= float(input("Enter first number: "))
# num2= float(input("Enter second number: "))

# if Operator == "+":
#     print(num1 + num2)
# elif Operator == "-":
#     print(num1 - num2)
# elif Operator == "*":
#     print(num1 * num2)
# elif Operator == "/":
#     print(round(num1 / num2, 2))
# else:
#     print("Invalid operator.")

#python weight converter
weight= float(input("Enter your weight:"))
unit= input("Enter the unit (K for kilograms, L for pounds): ")
if unit == "k":
    weight= weight * 2.205
    unit= "Lbs"
    print(f"Your weight is: {round(weight, 2)} {unit}")
elif unit == "l":
    weight= weight / 2.205
    unit = "kg"
    print(f"Your weight is: {round(weight, 2)} {unit}")
else:
    print("Invalid unit. Please enter 'K' for kilograms or 'L' for pounds.")
