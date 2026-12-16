# Q7: Take a number as input. Print whether it is positive, negative, or zero.

# n = int(input("Enter a number : "))

# if n == 0:
#     print("ZERO")
# elif n > 0:
#     print("Positive")
# else:
#     print("negative")


# Q8: Take two numbers as input. Print the greater of the two. If they are
# equal, print "Both are equal."

# num1 = int(input("Enter a number1 : "))
# num2 = int(input("Enter a number2 : "))

# if num1 > num2:
#     print(num1,"is greater")

# elif num1 < num2:
#     print(num2, "is greater")

# else:
#     print("Both are equal")


# Q9: Take a student's marks as input. Print their grade based on this scale:
# 90 and above → A
# 75 to 89 → B
# 60 to 74 → C
# 40 to 59 → D
# Below 40 → F

# a = int(input("Enter marks : "))
# if a >= 90:
#     print("Grade: A")
# elif a >= 75:
#     print("Grade: B")
# elif a >= 60:
#     print("Grade: C")
# elif a >= 40:
#     print("Grade: D")
# else:
#     print("Grade: F")


# Q10: Take a year as input. Check if it is a leap year. A year is a leap
# year if it is divisible by 4, but not by 100, unless it is also
# divisible by 400


# year = int(input("Enter a year: "))

# if year % 400 == 0:
#     print(f"{year} is a leap year")
# elif year % 100 == 0:
#     print(f"{year} is not a leap year")
# elif year % 4 == 0:
#     print(f"{year} is a leap year")
# else:
#     print(f"{year} is not a leap year")


# Q11: Take a person's age and whether they have a valid ID (True/False) as input. They
# can enter a venue only if they are 18 or older AND have a valid ID. Print the
# appropriate message.

# age = int(input("Enter a age : "))
# valid_id = str(input("Enter a valid id"))

# if age == 18 or valid_id :
#     print("Your are eligible")
# else:
#     print("You are ineligible")


# Q12: Take three numbers as input. Print the largest of the three without using any
# built-in function

# a = int(input("Enter a number : "))
# b = int(input("Enter a number : "))
# c = int(input("Enter a number : "))

# if a > b and a > c:
#     print(f"{a} is largest")
# elif b > a and b > c:
#     print(f"{b} is largest")
# else:
#     print(f"{c} is largest")


# Q13: Take a number as input. Using the ternary operator, print "Even"or"Odd" in a single line

# number = int(input("Enter a number :"))
# s = ("even" if number % 2 == 0 else "odd")
# print(s)

# Q14: A shop gives discounts based on purchase amount:
# Above 5000 → 20% discount
# Above 2000 → 10% discount
# Above 1000 → 5% discount
# 1000 or below → no discount


# purchase = int(input("Enter a  number : "))

# if purchase > 5000:
#     print(f"{purchase*0.2} is discount")
# elif purchase < 5000 and purchase > 2000:
#     print(f"{purchase*0.1} you got small discount")
# elif purchase < 2000 and purchase > 1000:
#     print(f"{purchase*0.05} you got small discount")
# else:
#     print("No discount")


# purchase = int(input("Enter a number: "))

# if purchase > 3000:
#     discount = purchase * 0.20
#     print("You get 20% discount")

# elif purchase > 2000:
#     discount = purchase * 0.10
#     print("You get 10% discount")

# elif purchase > 1000:
#     discount = purchase * 0.05
#     print("You get 5% discount")

# else:
#     discount = 0
#     print("No discount")

# print("Discount amount:", discount)
# print("Final amount:", purchase - discount)