# QUESTIONS :- 1 = Write a program that takes Salary as input. Using conditional statements,
#                  calculate the final tax rate based on these rules:
#                  • If salary < 30,000 → 5%
#                  • If salary is 30,000–70,000 → 15%
#                  • If salary > 70,000 → 25%

#  ANSWERS :-
# Salary = int(input("Enter Salary: "))
# if(Salary<30000):
#     tax = Salary*0.05
#     print("tax: ",tax)
# elif(Salary >= 30000 and Salary<=70000):
#     tax = Salary*0.15
#     print("tax: ",tax)
# else:
#     tax = Salary*0.25
#     print("tax: ",tax)


# QUESTIONS :- 2 = Write a function that takes two integers a and b and prints all even
#                  numbers between them (inclusive).

#  ANSWERS :-
# def print_even(a,b):
#  for i in range(a,b+1):
#     if(i%2==0):
#         print(i)
# a = int(input("enter a: "))
# b = int(input("enter b: "))
# print(print_even(a,b))


# QUESTIONS :- 3 =  Write a function that prints the digits of a number, n .
#                   For eg: n = 312 , there are 3 digits in it 3, 1 and 2 & we need to print them.

# ANSWERS :-
# METHOD 1
# def print_digits(n):
#     for digit in str(n):
#         print(digit,end=" ")
# n = int(input("Enter the value of n: "))
# print_digits(n)

# METHOD 2
# def print_digits(n):
#     while n>0:
#         digit = n%10
#         print(digit)
#         n = n // 10
# n = int(input("Enter number: "))
# print_digits(n)


# QUESTIONS :- 4 = Write a fuction to return the count the number of digits in a number,n.

# ANSWERS :-
# def count_digits(n):
#     count = 0
#     while n>0:
#         count += 1
#         n = n // 10
#     return count
# n = int(input("Enter number: "))
# print(count_digits(n))


# QUESTIONS :- 5 =  Write a function to return the sum of digits of a number, n .
# ANSWERS :-
# def sum_of_digits(n):
#     sum = 0
#     while n>0:
#         sum = sum + n%10
#         n = n // 10
#     return sum
# n = int(input("Enter number: "))
# print(sum_of_digits(n))


# QUESTIONS :- 6 =  Write a program to print all numbers from 1 to 100 that are divisible by both 3 and 5.
# ANSWERS :-
# for i in range(1,101):
#     if i % 3 == 0 and i % 5 == 0:
#         print(i)
#

# QUESTIONS :- 7 = Design a program to continuously input a number n from user & print if
#                  it is positive or negative until the user enters "Quit".
# ANSWERS :-
# def print_num(n):
#     if n >= 0:
#         print("Positive")
#     elif n < 0:
#         print("Negative")
#     else:
#         print("Quit")
# n = int(input("Enter the num: "))
# print_num(n)


# QUESTIONS :- 8 = Let's create a Simple Calculator that performs arithmetic operations. Create
#                  a function calculator(a,b,operation) that performs addition, subtraction,
#                  multiplication, or division based on the operation parameter.
#                  [operation parameter can have values '+', '-', '*' & '/'.
# ANSWERS :-
# def calculator(a,b,operation):
#     if operation == '+':
#         return a+b
#     elif operation == '-':
#         return a-b
#     elif operation == '*':
#         return a*b
#     elif operation == '/':
#         if b != 0:
#             return a/b
#         else:
#             return "Error: Division by zero"
#     else:
#         return "Invalid Operation"
# # Input from the users
# a = float(input("Enter first number: "))
# b = float(input("Enter Second number: "))
# operation = input("Enter operator(+,-,*,/): ")
#
# result = calculator(a,b,operation)
# print("Result: ", result)


# QUESTIONS :- 9 = Write a function is_Prime(n) that returns True if n is a prime number and
#                  False otherwise, using a loop.
# ANSWERS :-
# def is_prime(n):
#     if n<=1:
#         return False
#
#     for i in range(2,n):
#         if n % i == 0:
#             return False
#
#     return True
# n = int(input("Enter the number: "))
# print(is_prime(n))


# QUESTIONS :- 10 = Let’s create a “Number Guessing Game”. Given a secret number (already
#                   decided by you), write a program that asks the user to guess it and prints:
#                  • "Too high" if the guess is above the number
#                  • "Too low" if the guess is below
#                  • "Correct!" if the guess matches

# ANSWERS :-
secret_num = 7
def guess_num(n):
    if n > secret_num:
        print("Too high")
    elif n < secret_num:
        print("Too Low")
    else:
        print("Correct!")

n = int(input("Enter a num: "))
guess_num(n)