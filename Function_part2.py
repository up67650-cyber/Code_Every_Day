# Q42. Write a function called min_of_three that takes three numbers and returns
# the smallest without using any built-in function.

# def min_of_three(a : int, b : int, c : int):
#     if a < b and a < c:
#         return f"{a} is smallest"
#     elif b < a and b < c:
#         return f"{b} is mallest"
#     else:
#         return f"{c} is smallest"

# n1 = int(input("Enter a number : "))
# n2 = int(input("Enter a number : "))
# n3 = int(input("Enter a number : "))

# print(min_of_three(n1,n2,n3))


# Q43. Write a function called absolute_value that takes a number and returns
# its absolute value without using the built-in abs() function.

# def absolute_value(a: int):
#     if a < 0:
#         return -a
#     return a
# n = int(input("Enter a number : "))
# print(absolute_value(n))

# Q44. Write a lambda function that takes a number and returns its cube. Store
# it in a variable and call it

# square = lambda n : n * n
# print(square(10))


# Q45. Write a lambda function that takes a number and returns "Positive" and "Negative"

# sign = lambda n: "Positive" if n > 0 else "Negative"
# print(sign(7))    # Positive
# print(sign(-3))   # Negative
# print(sign(0))    # Negative

# Q.46. Write a function fizzbuzz(n) that takes a single number and prints "Fizz" if it's divisible by 3,"Buzz" if it's divisible by 5,
# "FizzBuzz" if it's divisible by both, otherwise print the number itself

# def fizz_buzz(n : int):
#     if n % 3 == 0 and n % 5 == 0:
#         return "fizzbuzz"
#     elif n % 3 == 0:
#         return "Fizz"
#     else:
#         return "Buzz"

# a = int(input("Enter a number : "))
# print(fizz_buzz(a))


# Q47. Write a function power(base, exp) that returns base raised to exp using a
# loop - no ** operator or pow() allowed.


# Q48. Write a function tax_calculator(income) that takes annual income and returns
# the tax amount based on these slabs:
# Up to 2,50,000 → No tax
# 2,50,001 to 5,00,000 → 5%
# 5,00,001 to 10,00,000 → 20%
# Above 10,00,000 → 30%

# def tax_calculator(income):
#     tax = 0

#     if income > 1000000:
#         tax += (income - 1000000) * 0.30
#         tax += 500000 * 0.20
#         tax += 250000 * 0.05
#     elif income > 500000:
#         tax += (income - 500000) * 0.20
#         tax += 250000 * 0.05
#     elif income > 250000:
#         tax += (income - 250000) * 0.05

#     return tax
# a = int(input("Enter a number : "))
# print(tax_calculator(a))