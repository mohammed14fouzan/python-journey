# Exercise 1

# Write a program where three people share a dinner bill of $127.50.
#  Calculate each person's exact share, rounded to 2 decimal places.
# total_bill = 127.50
# num_people = 3
# share = round(total_bill / num_people, 2)
# print(f"Each person's share is: ${share}")

#Exercise 2

#Take a total number of seconds (e.g., 7384) and convert it into hours, remaining minutes,
# and remaining seconds using floor division (//) and the modulo operator (%).
# total_seconds = 7384
# hours = total_seconds // 3600
# minutes = (total_seconds % 3600) // 60
# seconds = total_seconds % 60
# print(f"{hours} hours, {minutes} minutes, {seconds} seconds")

#Exercise 3
#Ask the user for an integer. Use the modulo operator (%)
#  to print 0 if the number is even and 1 if it is odd (without using if conditions).
# number= int(input("Enter an integer:"))
# print(number % 2)

#Exercise 4
#Temperature Extremes: Given daily temperatures recorded over a week: '[28, 31, 24, 35, 29, 22, 33]', find and print 
#the minimum temperature, the maximum temperature, and the absolute difference between them.
# Recorded_temperatures = [28, 31, 24, 35, 29, 22, 33]
# min_temp= min(Recorded_temperatures)
# max_temp= max(Recorded_temperatures)
# abs_difference= abs(max_temp - min_temp)
# print(f"Minimum temperature: {min_temp}")
# print(f"Maximum temperature: {max_temp}")   
# print(f"Absolute difference: {abs_difference}")

#Exercise 5
# arb_number = -42.5
# absolute_value= abs(arb_number)
# rounded_value= round(absolute_value)
# print("Absolute value of", arb_number, "is:", absolute_value)
# print("Rounded value:", rounded_value)

#Exercise 6
# value= 3
# exponent= value ** 7
# power= pow(value, 7)
# print("Using power operator:", power)
# print("Using exponentiation operator:", exponent)

#Exercise 7
# Calculate the area and circumference of a circle
import math
# radius = 7
# area = math.pi * radius ** 2
# circumference = 2 * math.pi * radius
# print(f"Area of the circle: {area}")
# print(f"Circumference of the circle: {circumference}")

#Exercise 8
#Calculate the hypotenuse of a right triangle given the lengths of the other two sides (9and 12).
base = 9
height = 12
hypotenuse = math.sqrt(pow(base,2) + pow(height,2))
print(f"Hypotenuse of the right triangle: {hypotenuse}")

#Exercise 9 
#A freight company packs boxes into containers.
#  If you have 47 boxes and each pallet holds 6 boxes, use math.ceil() 
# to determine the minimum number of full pallets required to move all boxes. 
# Then check how many full 6-box pallets you can make using math.floor().


