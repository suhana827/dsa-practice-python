
# num = int(input("enter any number:"))
# n = 1
# while True:
#     print(n)
#     n += 1
#     if n > num:
#         break



# num = int(input("Enter any number:"))
# for i in range(1,num+1):
#     print(i)
#     i += 1
# print()


#Map with int
# nums = [23,67,88,99]
# num2 = list(map(int,))
# print(num2)


#Map with strings
# words = ["hello","world"]
# words2 = list(map(str,words))
# print(words2)

# nums = list(map(int, input("Enter numbers separated by space: ").split()))
# print(nums)

# words = list(map(str, input("Enter words separated by space: ").split()))
# print(words)

# float = list(map(float, input("Enter any float value:").split()))
# print(float) 


# num1, num2 = map(int, input("Enter two numbers: ").split())
# while num2 > 0:
#     x = num1 % num2
#     num1 = num2
#     num2 = x
# hcf = num1          
# print(hcf)


#n/2(2a+(n-1)d)
# n = int(input("enter any number:"))
# a = 1
# d = 1
# sum = (n / 2) * (2 * a + (n - 1) * d)  
# print(sum)

# n = int(input("enter any number:"))
# sum = 0
# for i in range(1,n+1):
#     sum += i
# print(sum)
    

#finding the  factors of N number
# n = int(input("enter any number:"))
# for i in range(1, n//2):
#    if n%1 == 0:
#     print(i)
# print(n)
  

# N=int(input())
# if N % 3 == 0:
#     print(N)
# elif N % 3 == 1:
#     num = N - 1
#     print(num)
# else:
#     number = N + 1
#     print(number)


# c = int(input())
# a = [0,3,6,9]
# for i in a:
#     b = abs(c - i)
#     if b == 1 or b == 0:
#         print(i)



# def construct_array(N):
#     if N % 2 != 0:
#         return [-1]  
    
#     result = []
#     for i in range(N // 2):
#         result.extend([1, -1])  
#     return result
# print(construct_array(16))



#  Square numbers from 1 to 5
# squares = [x**2 for x in range(1,6)]
# print(squares)


# even = [x for x in range(10) if x % 2 == 0]
# print(even)


#  {key_expr: value_expr for item in iterable if condition}
   
# squares = {x: x**2 for x in range(1, 4)}
# print(squares)

# even = {x: x for x in range(10) if x % 2 == 0 }
# print(even)


# gen = (x**2 for x in range(1, 4)) 
# for val in gen:
#     print(val)


# Create a list of squares of numbers from 1 to 5 using list comprehension.
# squares = [x ** 2 for x in range(1,6)]
# print(squares)


# Create a set of even numbers between 1 and 10 using set comprehension.
# even_num = {x for x in range(1,11) if x % 2 == 0}
# print(even_num)


# Create a dictionary where keys are numbers from 1 to 3 and values are their cubes using dictionary comprehension.
# key_value = {x: x**3 for x in range(1,4)}
# print(key_value)


# Use a generator expression to create a generator that produces squares of numbers from 1 to 5.
# Then print each square using a loop.
# gen = (x**2 for x in range(1, 6))
# print(list(gen))

# Reverse a String: Write a program to reverse a string using a loop.
# word = input("Enter a word: ")
# reversed_word = ""
# i = len(word) - 1
# while i >= 0:
#     reversed_word += word[i]
#     i -= 
# print("Reversed word:", reversed_word)


# for
# word = input("Enter a word: ")
# reversed_word = ""
# for i in range(len(word) - 1, -1, -1):
#     reversed_word += word[i]
# print("Reversed word:", reversed_word)

    
# word = input("Enter a word: ")
# reversed_word = word[::-1]
# print("Reversed word:", reversed_word)



# Find the First Repeated Character: Given a string, find the first repeated character using a for loop and break

# Write a program to calculate the SQUARE and CUBE of numbers 2, 3, and 4
