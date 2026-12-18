# Q35. Write a function that ask a number from user and prints if that
# number is odd or even.

# def odd_even(n: int) -> str:
#     if n % 2 == 0:
#         return f"{n} is Even"
#     return f"{n} is Odd"


# a = int(input("Enter a number: "))
# print(odd_even(a))


# Q36. Write a function that print all the factors of a number entered by user.

# def factors(n: int):
#     print(f"Factors of {n} are:")
#     for i in range(1, n + 1):
#         if n % i == 0:
#             print(i)


# a = int(input("Enter a number: "))
# factors(a)
    

# Q37. Write a function called add that takes two numbers as parameters
# and prints their sum

# def add(a : int, b : int):
#     return a + b
# print(add(3,7))


# Q38. Write a function called rectangle_area that takes length and breadth
# as parameters and prints the area.

# def rectangle_area(length : int, breadth: int):
#     return length * breadth
# l = int(input("Enter a length"))
# b = int(input("Enter a breadth"))
# print(rectangle_area(l,b))

# Q39. Write a function called find_max that takes three numbers as
# parameters and prints the largest one.

# def find_max(a : int,b : int,c : int):
#     if a > b and a > c:
#         return f"{a} is largest"
#     elif b > a  and b > c:
#         return f"{b} is largest"
#     else:
#         return f"{c} is largest"

# num1 = int(input("Enter a number : "))
# num2 = int(input("Enter a number : "))
# num3 = int(input("Enter a number : "))
# print(find_max(num1,num2,num3))

# Q40. Write a function called discount_price that takes original_price
# and discount_percent as parameters and prints the final
# price after discount.

# def discount_price(original_price: int, discount_percent: int) -> int:
#     return original_price - original_price * discount_percent / 100


# a = int(input("Enter the original price: "))
# b = int(input("Enter the discount percent: "))
# print("The final price is", discount_price(a, b))



# Q41. Write a function called square that takes a number and returns its square.
# Store the result and print it.

# def square(n : int):
#     return n * n
# a = int(input("Enter a number : "))
# print(square(a))