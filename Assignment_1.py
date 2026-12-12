'''
Python Fundamentals
(Assignment1)
'''
import math
from itertools import product

# 1 -  Write a program that asks the user for their name and age, then prints a
# sentence like:
# Output - Hello Shradha, you are 21 years old!
#ANSWERS :-
# a = input("Name: ")
# b = input("Age: ")
# print(a,b)


# 2 -  Take two numbers as input from the user and print their sum, difference, product, and quotient.
#ANSWERS :-
# a = int(input("Enter a: "))
# b = int(input("Enter b: "))
# sum = a+b
# print(sum)
# difference = a-b
# print(difference)
# product = a*b
# print(product)
# division = a/b
# print(division)


# 3 - Ask the user to enter two integers and one float. Convert them all to floats and print their average.
# ANSWERS :-
# a = int(input("1st Integer: "))
# b = int(input("2nd Integer: "))
# c = float(input("1st Float: "))
# sum = a+b+c
# avg = sum/3
# print(avg)


# 4 - The user enters a string containing a number (e.g., "45" ). Convert it to:
# • an integer
# • a float
# • a string again
# Print all three values with their types.
# ANSWERS :-
# user enters a string containing a number
# a = "45"
# # convert to integer
# num_int = int(a)
# # convert to float
# num_float = float(a)
# # convert back to string again
# num_string_again = str(a)
#
# # print values with their types
# print(num_int, type(num_int))
# print(num_float, type(num_float))
# print(num_string_again, type(num_string_again))


# 5 - Evaluate and print the result of the following expression:
# x = 10 + 3 * 2 ** 2
# Based on what you learnt in the lecture explain why the output is what it is.
# ANSWERS :-
# a = 10+3*2**2
# '''
# a = 10+3*4
#   = 10+12
#   = 22
# '''
# print(a)


# 6 -  Write a program to swap values of two numbers entered by the user.
# ANSWERS :-

#  METHOD 1 - USING A THIRD VARIABLE
# a = input("Enter first number: ")
# b = input("Enter second number: ")
# # Swapping using third value
# temp = a
# a = b
# b = temp
# # Print result
# print("After Swapping")
# print("a =", a)
# print("b =", b)

#  METHOD 2 - WITHOUT USING A THIRD VARIABLE
# a = input("Enter first number: ")
# b = input("Enter second number: ")
# # Swapping without third variable
# a,b=b,a
# # Print result
# print("After Swapping")
# print("a =", a)
# print("b =", b)


# 7 - Ask the user for a temperature in Celsius (string input). Convert it to
# float, then calculate and print temperature in Fahrenheit.
# Conversion formula: FahrenheitTemp = (CelsiusTemp ∗ (9/5)) + 32
# ANSWERS :-
# # Ask user for temperature in Celsius (string input)
# celsius_str = input("Enter temperature in Celsius: ")
#
# # Convert string to float
# celsius = float(celsius_str)
#
# # Convert Celsius to Fahrenheit
# fahrenheit = (celsius * (9/5)) + 32
#
# # Print result
# print("Temperature in Fahrenheit:", fahrenheit)


# 8 -  Take the radius (r) as user input and print the area.
# Use the formula: Area = π * r² (value of π = 3.14)
#  ANSWERS :-
# r = float(input("Enter a radius: "))
# a = math.pi * (r**2)
# Area = float(a)
# print(Area)


# 9 - Ask the user for: Principal (P), Rate (R), Time (T). Convert all to and
# float compute simple interest:
# SI = (P ∗ R ∗ T)/100
# ANSWERS :-
# principal_str = input("Enter a Principal: ")
# P = float(principal_str)
# rate_str = input("Enter a Rate: ")
# R = float(rate_str)
# time_str = input("Enter a Time: ")
# T = float(time_str)
# SI = (P*R*T)/100
# Simple_Interest = float(SI)
# print("SIMPLE INTEREST : ", Simple_Interest)


# 10 -  Take a decimal number as input (like 45.78 ) and output its:
# • integer part - 45
# • fractional part - .78
# ANSWERS :-
# METHOD 1
# a = float(input("Enter a decimal: "))
# integer_part = int(a)
# print(integer_part)
# fractional_part = float(a%1)
# print(fractional_part)

# METHOD 2
num = float(input("Enter a decimal number: "))
integer_part = int(num)
fractional_part = num - integer_part
print("Integer part: ", integer_part)
print("Fractional part: ", fractional_part)
