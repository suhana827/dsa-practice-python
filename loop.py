# Print numbers from 1 to 10.
# for i in range(1,11):
#     print(i)

#while
# i = 1
# while i <= 10:
#     print(i)
#     i += 1

# Print even numbers from 1 to 20.
# for  i in range(2,22,2):
#     print(i)

#while
# i = 1
# while i <= 20:
#     if i%2 == 0:
#         print(i)
#     i += 1


# Print odd numbers from 1 to 20.
# for i in range(1,21,2):
#     print(i)

#while
# i = 1
# while i <= 20:
#     if i % 2 != 0:
#         print(i)
#     i+=1

#Print numbers in reverse from 10 to 1.
# for i in range(10,0,-1):
#     print(i)

#while
# i = 10
# while i > 0:
#     print(i)
#     i -= 1


#Print the multiplication table of 5.
# for i in range(5,55,5):
#     print(i)

#while
# i = 5
# while i <= 50:
#     print(i)
#     i += 5

#Find the sum of numbers from 1 to N.
# n = int(input("enter any number:"))
# sum = 0
# for i in range(1,n+1):
#     sum += i
# print(sum)

#while
# i = 1
# sum = 0
# n = int(input("enter any number:"))
# while i <= n:
#     sum += i
#     i += 1
# print(sum)

#Find the product of numbers from 1 to N (factorial)
# n = int(input("enter any number:"))
# product = 1
# for i in range(1, n+1):
#     product = product * i
# print(product)

#while
# i = 1
# product = 1
# n = int(input("enter any number:"))
# while i <= n:
#     product = product*i
#     i += 1
# print(product)

#Print all multiples of 3 from 1 to 50.
# for i in range(1,51):
#     if i % 3 == 0:
#         print(i)

#while
# i  = 1
# while i <= 50:
#     if i % 3 == 0:
#         print(i)
#     i += 1


#Find the sum of even numbers between 1 and N.
# def sum_number():
#     n = int(input("Enter any number: "))
#     total = 0
#     for i in range(1, n + 1):
#         if i % 2 == 0:
#             total += i
#     print("Sum of even numbers is:", total)
# sum_number()

#while
# def sum_number():
#   n = int(input("enter any number:"))
#   i = 1
#   sum = 0

#   while i <= n:
#     if i % 2 == 0:
#         sum += i
#     i += 1
#   print(sum)
# sum_number()

#Find the sum of odd numbers between 1 and N.
# def sum_num():
#     num = int(input("Enter any number:"))
#     sum = 0
#     for i in range(1, num+1):
#         if i % 2 != 0:
#             sum += i
#         i += 1
#     print(sum)
# sum_num()

#while
# def sum_num():
#  N = int(input("enter any number:"))
#  sum = 0
#  i = 1
#  while i <= N:
#    if i % 2 != 0:
#     sum += i
#    i += 1
#  print(sum)
# sum_num()

#Print the square of numbers from 1 to 10.
# for i in range(1,11):
#  print(i*i)
#  i += 1

# while
# i = 1
# while i <= 10:
#     print(i*i)
#     i += 1


#Find the count of digits in a number
# def num_count():
#     n = input("Enter any number: ") 
#     count = 0
#     for digit in n:
#         count += 1
#     print("Number of digits:", count)

# num_count()


# def num_count():
#     n = int(input())
#     count = 0
#     while n > 0:
#         n = n // 10
#         count += 1
#     print(count)
# num_count()

# Find the sum of digits of a number 
# def num_sum():
#     n = int(input("Enter number:"))
#     sum = 0
#     while n > 0:
#         digit = n % 10
#         sum += digit
#         n = n // 10
#     print(sum)
# num_sum()

#Reverse a number 
# n = int(input())
# r = 0
# while n > 0:
#    digit = n % 10
#    r = r * 10 + digit
#    n = n // 10
# print(r)

#Check if a number is palindrome
# n = int(input())
# r = 0
# original = n
# while n > 0:
#     digit = n % 10
#     r = r * 10 + digit
#     n = n // 10
# print(r)
# if r == original:
#     print(r, "yes it is reverse")

#Find the factorial of a number.
# n = int(input())
# digit = 1
# for i in range(1, n+1):
#     digit = digit * i
# print(digit)
  
#while
# n = int(input())
# i = 1
# product = 1
# while i <= n:
#     product = product * i
#     i += 1
# print(product)

#Find the greatest digit in a number.
# n = int(input("Enter a number: "))
# max_digit = 0

# while n > 0:
#     digit = n % 10
#     if digit > max_digit:
#         max_digit = digit
#     n = n // 10


# sum of digits
# Num = "1234" 
# def sum_digit(Num):
#   sum = 0
#   for i in Num:
#     digit = int(i)
#     sum += digit
#   print(sum)
 
# sum_digit(Num)




# first repeated character
# s = "abacbad"
# seen = set()

# for char in s:
#     if char in seen:
#         print("First repeated character:", char)
#         break
#     seen.add(char)







# word = "Suhana"
# reverse_string = ""
# for i in range(len(word)-1,-1,-1):
#     reverse_string += word[i]

# print(reverse_string)


# word = "suhana"
# reverse_string = word[::-1]
# print(reverse_string)


# import itertools

# colors = ['red', 'green', 'blue']
# cycler = itertools.cycle(colors)
# for i in range(10):
#     print(next(cycler), end=" ")



# BREAK AND CONTINUE


# i = 1
# while i <= 10:
#    if i == 5:
#       break
#    print(i) 
#    i +=1
 
  
# i = 1
# while i <= 10:
#     i += 1
#     if i % 2 == 0:
#       continue
      
#     print(i)


# i = 1
# while i <= 10:
#     if i == 4:
#         i += 1
#         continue 
#     if i == 8:
#         break     
#     print(i)
#     i += 1


# i = 10
# while i <= 50:
#     if i % 7 == 0:
#         break
#     print(i)
#     i += 1


# i = 1
# while i <= 20:
  
#     if i % 3 == 0:
#      i += 1
#      continue
   
#     print(i)
#     i += 1
    
  
# P = float(input())
# R = float(input())
# T = float(input())
# SI = P*R*T/100
# print(SI)
    
# sum = 0
# while True:
#     n = int(input())
#     if n == -1:
#         break
#     sum += n
# print(sum)


# Write a program to convert a given temperature from Celsius to Fahrenheit using the formula (C * 9/5) + 32.
# Only accept temperatures in the range from 0°C to 100°C.

# Celcius = int(input())
# if Celcius >= 0 and Celcius <= 100:
#     farenheit = (Celcius*9/5)+32
#     print(farenheit)
# else:
#     ("Temperature is inapropriate")


# Write a program to take an upper limit N as input from the user and multiply all 
# positive even numbers up to N together,then print the product.

# N = int(input())
# i = 1
# product = 1
# while i <= N:
#  if i % 2 == 0:
#   product *= i
#  i += 1
# print(product)


# Write a program that prints numbers from 1 to 10, 
# but it should skip printing the number 6.

# i = 1
# while i <= 10:
#     if i == 6:
#         i += 1
#         continue
#     print(i)
#     i += 1


# Write a program to print numbers from 1 to 20,
# but stop the loop when the number 13 is reached.
# i = 1
# while i <= 20:
#     if i == 13:
#         break
#     print(i)
#     i+=1


# Create a program that prints numbers from 1 to 30,
# but skip all numbers that are divisible by 5.
# i = 1
# while i <= 30:
#     if i % 5 == 0:
#         i += 1
#         continue
#     print(i)
#     i+=1


# Simulate a game loop where the program asks the user to guess a secret number.
# Break the loop if the guess is correct.Otherwise, keep asking.

# while True:
#     n = int(input("Guess the correct number:"))
#     if n == 14:
#         break
# print("You won!")


# number = int(input())
# i = 1
# sum = 0

# while i <= number:
#     if i % 2 == 0:
#         i += 1
#         continue
#     sum += i
#     if sum > 50:
#         break
#     i += 1

# print(sum)

# print number till 5 series
# input 3
# output: 3,9,27,81,243

# n = int(input())
# i = 1
# product = 1
# while i <= 5:
#  product = product * n
#  print(product)
#  i += 1


n = int(input()) 
product = 1 
for i in range(1,6):
    product = product * n
    print(product)
    i += 1


    