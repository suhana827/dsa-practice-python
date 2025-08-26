# Conditional Statements
# Write a Python program that takes an integer input from the user and prints whether the number is positive, negative, or zero.
# num = int(input())
# if num == 0:
#     print(num,"zero")
# elif num > 0:
#     print(num,"positive")
# else:
#     print(num,"negative")



# Write a program that takes age as input and prints:
# "Child" if age < 13 ,"Teen" if 13–19, "Adult" if 20–59, "Senior" if 60 or above
# age = int(input())
# if age < 13:
#     print("child")
# elif age == 13 or age <= 19:
#     print("Teen")
# elif age == 20 or age <= 59:
#     print("Adult")
# else:
#     print("senior citizen")



# Given a list of numbers, write a Python program to check if all numbers in the list are even or not.
# list = [2,3,4,5,6,7,8]
# count = 0
# for i in list:
#     if i % 2 == 0:
#         count += 1
# if count == len(list):
#     print("even")
# else:
#     print("not even")
 

# Write a Python program that prints "Leap Year" if a given year is a leap year, and "Not a Leap Year" otherwise.
# year = int(input())
# if year % 400 == 0:
#     print("leap year")
# elif year % 4 == 0 and year % 100 != 0:
#     print("leap year")
# else:
#     print("not a leap year")



# Loops
# Write a Python program to print all numbers from 1 to 10 using a for loop
# for i in range(1,11,1):
#     print(i)
#     i += 1

# i = 1
# while i <= 10:
#     print(i)
#     i += 1


# Using a while loop, print the sum of all numbers from 1 to a given number n (inclusive).
# num = int(input())
# n = 15
# i = 1
# while i <= n:
#     print(i)
#     i += 1



# Write a Python program that prints all even numbers between 1 and 50.
# for i in range(1,51):
#     print(i)
#     i += 1


# Use a loop to count how many digits are in a given number (e.g., 12345 → 5 digits).
# def num_count():
#  n = input("Enter any number: ") 
#  count = 0
#  for digit in n:
#     count += 1
#     print("Number of digits:", count)

# num_count()

# Write a program that prints the square of each number from 1 to 10.
# for i in range(1,11):
#     print(i * i)
#     i += 1




# Write a Python program to print the first n Fibonacci numbers using a for loop.
# n = 6
# a = 0
# b = 1
# for i in range(n):
#     print(a)
#     next = a + b
#     a = b
#     b = next


# Arrays (Lists in Python)
# Write a Python program to find the maximum and minimum elements in a list.

# import array
# arr = array.array("i", [10,20,30,40])
# print(max(arr))
# print(min(arr))



# for in loop
# numbers = [-10, 70, 30, 2]
# maximum = numbers[0]
# minimum = numbers[0]
# for num in numbers:
#     if num > maximum:
#         maximum = num
#     if num < minimum:
#         minimum = num

# print("Maximum:", maximum)
# print("Minimum:", minimum)

      
# while
# numbers = [-10, 70, 30, 2]
# i = 0
# maximum = numbers[0]
# minimum = numbers[0]
# while i < len(numbers):
#     if numbers[i] > maximum:
#         maximum = numbers[i] 
#     if numbers[i] < minimum:
#             minimum = numbers[i]
#     i += 1
# print(maximum)
# print(minimum)



# for
# numbers = [-10, 70, 30, 2]
# maximum = numbers[0]
# minimum = numbers[0]
# for i in range(len(numbers)):
#     if numbers[i] > maximum:
#         maximum = numbers[i] 
#     if numbers[i] < minimum:
#             minimum = numbers[i]
#     i += 1
# print(maximum)
# print(minimum)


# Given a list of numbers, write a Python program to find the sum of all elements in the list.
# num = [10,20,30,10]
# sum = 0
# for i in num:
#     sum += i
#     i += 1
# print(sum)


# Write a program that takes 5 numbers from the user, stores them in a list, and prints the list.
# num1 = list(map(int, input("Enter 5 numbers separated by space: ").split()))
# num = []
# num.append(num1)
# print(num)


# Write a Python program to count how many times a specific number appears in a list.
# num = [2,3,4,5,6,2,3,5,5]
# target = 5
# i = 0
# count = 0
# while i < len(num):
#     if num[i] == target:
#         count += 1
#     i += 1
# print(count)
 
# for loop
# num = [2,3,4,5,6,2,3,5,5]
# target = 5
# count = 0
# for i in range(len(num)):
#     if num[i] == target:
#         count += 1
#     i += 1
# print(target,"=",count)


# for in
# num = [2,3,4,5,6,2,3,5,5]
# numbers = []
# target = 5
# count = 0
# for i in num:
#     if i == target:
#         count += 1
# print(count)

# Given a list of numbers, create a new list with only the numbers greater than 10.
# num = [11,1,2,23,5,67,8,9,10]
# numbers =[]
# for i in num:
#     if i > 10:
#         numbers.append(i)
# print(numbers)



# for loop
# num = [11,1,2,23,5,67,8,9,10]
# numbers =[]
# for i in range(len(num)):
#     if num[i] > 10:
#         numbers.append(num[i])
#     i += 1
# print(numbers)


# while loop
# num = [11,1,2,23,5,67,8,9,10]
# numbers =[]
# i = 0
# while i < len(num):
#     if num[i] > 10:
#         numbers.append(num[i])
#     i += 1
# print(numbers)





# 1.Basic Array Questions (array module)
# Create and Traverse an Array
# Create an integer array with values [5, 10, 15, 20] and print all elements one by one using a loop.

# arr = [5, 10, 15, 20]
# for i in arr:
#     print(i)
  

# 2.Insert an Element at a Specific Position
# Insert the number 12 at index 2 in the array [5, 10, 15, 20].

# arr = [5, 10, 15, 20]
# arr.insert(3,10)
# print(arr)


# 3.Delete an Element
# Remove the value 15 from the array [5, 10, 15, 20].

# arr = [5,10,15,20]
# arr.remove(10)
# print(arr)


# 4.Search for an Element
# Write a function that searches for an element x in the array and returns its index (or -1 if not found).

# def element_find():
#     element = int(input())
#     arr = [10,20,40,59,96]
#     for i in range(len(arr)):
#         if arr[i] == element:
#             print(i, "==", element)
#             break
#     else:
#       print("-1", "not found")
# element_find()



# Create a 1D NumPy Array of Numbers 1 to 10
# Use np.arange() and print the array.

# import numpy as np
# arr = np.arange(1,11)
# print(arr)


# Given two arrays a = np.array([1, 2, 3]) and b = np.array([4, 5, 6]), perform and print:
# a + b, a * b, a ** 2

# import numpy as np
# a = np.array([1,2,3])
# b = np.array([4,5,6])
# print(a*b)
# print(a+b)
# print(a**2)


# Reshape a 1D Array to 2D (Matrix)
# Convert a 1D array of 9 elements into a 3 x 3 matrix.

# import numpy as np
# arr = np.array([1, 2, 3, 4, 5, 6, 7, 8, 9])
# matrix = arr.reshape(3, 3)
# print(matrix)


# Find Maximum and Mean
# Given a NumPy array arr = np.array([10, 20, 5, 15]), find:
# Maximum value , Mean value
# import numpy as np
# arr = np.array([10,20,15,10])
# print(max(arr))
# print(np.mean(arr))

# x = 1
# y = 0
# while x < 7:
#   if x == 4:
#     break
#   y += x
#   x += 1
# print(y)


# Given a NumPy array, return only the even elements.

# import numpy as np
# arr = np.array([10, 15, 22, 33, 40, 55, 60])
# even_elements = arr[arr % 2 == 0]
# print("Even elements:", even_elements)


