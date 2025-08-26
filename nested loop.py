#Nested loop
#Print squares of numbers in triangle shape:
# num = 1
# rows = 4
# for i in range(1, rows+1):
#     for j in range(i):
#         print(num**2, end=" ")
#         num += 1
#     print()

#Same number in each row:
# row = 4
# for i in range(1,row+1):
#     for j in range(i):
#         print(i, end=" ")
#     print()

# Reverse numbers in each row:
# num = 1
# for i in range(1, 5):
#     last = num + i - 1
#     for j in range(last, num - 1, -1):
#      print(j, end=" ")
#     print()
#     num = last + 1 

#Right-aligned triangle:
# num = 1
# rows = 4  
# for i in range(1, rows + 1):
#     for j in range(rows - i):  
#         print(" ", end=" ")
#     for k in range(i):  
#         print(num, end=" ")
#         num += 1 
#     print()


# Odd numbers only:
# num = 1  
# row = 4  
# for i in range(1, row + 1):
#     for j in range(i):     
#         while num % 2 == 0:  
#             num += 1  
#         print(num, end=" ")  
#         num += 1  
#     print()  

# Print numbers 1 to 5 using a for loop.
# for i in range(1,6):
#     print(i)

# Print numbers from 5 to 1 using a for loop.
# for i in range(5,0,-1):
#     print(i)
 
# i = 5
# while i > 0:
#   print(i)
#   i -= 1
   

# for i in range(1, 5):
#     for j in range (i):
#         print("*", end=" ")
#     print()

# i = 1
# while i <= 4:
#     print("*", end=" ")
#     i += 1

# n = 4
# for i in range(1,n+1):
#     for j in range(1,i):
#        print(j, end=" ")
#     print() 


# Print a triangle of stars with 5 rows:

# for i in range(1,6):
#    for j in range(i):
#       print("*", end=" ")
#    print()

# Print the following pattern using nested loops (numbers in each row increase by 1)
# rows = 4
# for i in range(1,rows+1):
#     for j in range(i):
#         print(i, end=" ")
#     print()  
    

# for i in range(6,1,-1):
#    for j in range(i):
#       print("*", end=" ")
#    print()



# 10
# 9 8
# 7 6 5
# 4 3 2 1

# num = 10
# for i in range(1,5):
#     for j in range(1,i+1):
#         print(num, end=" ")
#         num -= 1
#     print()

# num = 1
# for i in range(1,5):
#     for j in range(1, i+1):
#         print(num, end=" ")
#         num += 1
#     print()


# printing table from 1 to 5

# for i in range(1,6):
#     for j in range(1, 11):
#         print(i*j, end=" ")
#     print() 



# for i in range(1,5):
#     for j in range(1,i+1):
#      print(j, end=" ")
#     print()


# 1
# 2 2
# 3 3 3
# 4 4 4 4

# for i in range(1,5):
#     for j in range(1,i+1):
#         print(i, end=" ")
#     print()


# Nested Loops
# Write a Python program to print a multiplication table (1-10) using nested loops.
# for i in range(1, 11):
#     for j in range(1, 11):
#         print(i * j, end="\t")  
#     print()  


# Write a Python program to print a triangle pattern of stars (*) with n rows using nested loops.
# n = int(input())
# for i in range(1,n+1):
#     for j in range(i):
#         print("*", end=" ")
#     print()



# ****
# ***
# **
# *

# for i in range(4,0,-1):
#     for j in range(i):
#         print("*", end=" ")
#     print()


# 1 1 1 1
# 2 2 2 2
# 3 3 3 3
# 4 4 4 4

# for i in range(1,5):
#     for j in range(1,5):
#         print(i, end=" ")
#     print()


# 1 1 1 1
# 2 2 2
# 3 3
# 4

# for i in range(4,0,-1):
#     for j in range(i):
#         print(i, end=" ")
#     print()




# Print the following pattern (using nested loops):
# 1
# 1 2
# 1 2 3
# 1 2 3 4

# for i in range(1, 5):
#     for j in range (1,i+1):
#         print(j, end=" ")
#     print()

# n = int(input())
# for i in range(1,n+1):
#     for j in range(1,n+1):
#         print(i, end=" ")
#     print()


# Print a Square of Stars
# * * * *
# * * * *
# * * * *
# * * * *

# for i in range(1,5):
#     for j in range(1,5):
#         print("*", end=" ")
#     print()


# Print a Right-Angled Triangle of Stars
# *
# * *
# * * *
# * * * *

# for i in range(1,5):
#     for j in range(1,i+1):
#         print("*", end=" ")
#     print()


# Multiplication Table (1 to 5)
# for i in range(1,6):
#     for j in range(1,11):
#         print(i*j, end=" ")
#     print()



# N = int(input())
# i = 1
# product = 1
# while i <= N:
#   if i % 2 != 0:
#     i += 1
#     continue
#   product = product * i
  # product*=i
#   i += 1
# print(product) 
 



