# Q15. Print all the numbers which are divisible by 3 and 5, from 1 to 100.
# i = 1
# while i <= 100:
#     if i % 3 == 0 and i % 5 == 0:
#         print(i)
#     i += 1

# Q16. Sum of all the numbers from 1 to 100

# num = 1
# total = 0

# while num <= 100:
#     total += num
#     num += 1

# print("Sum from 1 to 100:", total)

# Q17. Sum of all the numbers from 1 to 100 divisible by 2 and 7.

# i = 1
# sum = 0
# while i <= 100:
#     if i % 2 == 0 and i % 7 == 0:
#         sum += i
#     i += 1
# print(sum)

# Q18. Ask a number from the user, print the multiplication table upto 10

# num = int(input("Enter a number"))
# i = 1
# while i <= 10:
#     print(num, "x", i, "=", num * i)
#     i += 1


# Q19. Ask a number from the user, and print all the factors.

# n = int(input("Enter a number: "))
# i = 1
# while i <= n:
#     if n % i == 0:
#         print(i)
#     i += 1


# Q20. Take numbers as input from the user one by one. Skip negative
# numbers and keep adding the positive ones. Stop when the user
# enters 0 and print the total. (Uses both continue and break.)

# sum = 0
# for n in range(1, 1000000):      # long enough to act as "infinite"
#     n = int(input("Enter a number (0 to stop): "))

#     if n < 0:
#         continue                 # skip negative numbers
#     if n == 0:
#         break                    # stop the loop

#     sum += n

# print("Total =", sum)