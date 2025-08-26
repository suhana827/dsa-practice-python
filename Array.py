# Write a program to find the sum of all elements in a list.
# num = [3,5,7,8,9,34]
# sum = 0
# for i in num:
#     sum += i
#     i += 1
# print(sum)


# Given a list of numbers, find the largest one.
# num = [2,4,5,6,34,8]
# digit = num[0]
# for i in num:
#   if digit < i:
#     digit = i
# print(digit) 


# Count how many even and odd numbers are in a list.
# num = [1,2,3,4,5,6,7,8,9]
# even_count = 0
# odd_count = 0
# even_num = []
# odd_num = []
# i = 0
# while i < len(num):
#     if num[i] % 2 == 0:
#         even_count += 1
#         even_num.append(num[i])
#     else:
#         odd_count += 1
#         odd_num.append(num[i])
#     i += 1
# print(even_count,even_num," ", odd_count, odd_num)
    
# Write a program to reverse a list without using reverse()
# numbers = [1,3,5,6,8]
# i = -1
# while i >= -len(numbers):
#     print(numbers[i])
#     i -= 1

#for loop
# numbers = [2, 3, 4, 5, 6, 7]
# for i in range(-1, -len(numbers)-1, -1):
#     print(numbers[i])


# Find the second largest element in a list.
# arr = [2, 3, 5, 8, 9, 22]

# largest = arr[0]
# second_largest = arr[0]

# for i in arr:
#     if i > largest:
#         second_largest = largest
#         largest = i
#     elif i > second_largest and i != largest:
#         second_largest = i

# print("Second largest:", second_largest)


# Given a list, print each element on a new line.
# list = [10,20,30,40,50]
# i = 0
# while i < len(list):
#     print(list[i])
#     i += 1

# for 
# list = [10,20,30,40,50]
# for i in range(0,len(list)):
#     print(list[i])
#     i += 1


# Add all the numbers in a list and print the total.
# list = [10,20,4,56,] 
# i = 0
# sum = 0
# while i < len(list):
#     sum += list[i]
#     i += 1
# print(sum)
    


# NumPy arrays


# import numpy as np  
# arr = np.zeros((2, 3))
# print(arr)

# arr = np.zeros((2,3))
# print(arr)

# Create a 1D array with 5 elements, all set to 0.
# import numpy as np
# arr = np.zeros(5,)
# print(arr)

# Create a 2D array (3 rows, 4 columns) filled with 1s.  
# import numpy as np
# arr = np.ones((3,4))
# print(arr)
     
# Create a 3x3 identity matrix using NumPy.
# import numpy as np
# arr = np.eye(3,)
# print(arr)

# Create a 2D array with elements from 1 to 6 and print its
# import numpy as np
# arr = np.array([[1,2,3],[4,5,6]])
# print(arr.shape)
# print(arr.ndim)
# print(arr.dtype)
# print(arr.size)

# Create a 1D array with 7 numbers and check:
# import numpy as np
# arr = np.array([1,2,3,4,5,6,7])
# print(arr.shape)
# print(arr.ndim)


# Array Indexing and Slicing
# import numpy as np
# arr = np.array([[10, 20, 30], [40, 50, 60], [70, 80, 90]])
# print(arr[1, 2])     # Element in 2nd row, 3rd column => 60
# print(arr[0])        # First row => [10 20 30]
# print(arr[:, -1])    # Last column => [30 60 90]
# print(arr[-2:])      # Last two rows => [[40 50 60], [70 80 90]]

# Create a 1D array of 10 elements (use np.arange()), and:
# Slice the first 5 elements.
# Slice the last 5 elements.
# import numpy as np
# arr = np.arange(1, 11)  
# print("Original array:", arr)
# First 5 elements (index 0 to 4)
# print("First 5 elements:", arr[:5])
# Last 5 elements (index 5 to end)
# print("Last 5 elements:", arr[-5:])



# Create two 1D arrays:
# import numpy as np
# arr1 = np.array([1,2,3,3])
# arr2 = np.array([1,6,7,8])
# print(arr1+arr2)
# print(arr1*arr2)
# print(arr1**arr2)
# print(arr1 - arr2)


# Create a 2D array and perform the following operations:
# Add 5 to every element.
# Multiply the entire array by 2.
# Find the transpose of the array.
# import numpy as np
# arr = np.array([[1, 2, 3], [3, 4, 6]])
# added = arr + 5
# print("After adding 5:\n", added)
# multiplied = arr * 2
# print("After multiplying by 2:\n", multiplied)
# transposed = arr.T
# print("Transpose of the array:\n", transposed)


# array module 
# import array

# arr = array.array('i', [10, 20, 30])
# arr.append(40)
# arr.insert(1, 15)
# arr.remove(20)
# arr.reverse()

# print("Array:", arr)
# print("Length:", len(arr))
# print("Max:", max(arr))
# print("Min:", min(arr))
# print("Sum:", sum(arr))
# print("Typecode:", arr.typecode)
# print("Buffer Info:", arr.buffer_info())



# Multidimensional array
# matrix = [
#     [1, 2, 3],
#     [4, 5, 6],
#     [7, 8, 9]
# ]
# for row in matrix:
#     for val in row:
#         print(val, end=" ")
#     print()



# arr = [-3,4,-1,5,-4,2]
# def kadan_algo(arr):
#     max = float("-inf")
#     sum = 0
#     n = len(arr)
#     for i in range(n):
#         sum += arr[i]
#         if sum > max:
#             max = sum
#         if sum < 0:
#             sum = 0
#     return max
# print(kadan_algo(arr))



def twoSum(nums, target):
    i = 0
    j = i + 1
    while i < len(nums) and j < len(nums):
        if nums[i] + nums[j] == target:
            return i, j
        elif nums[i] + nums[j+1] == target:
            return i, j+1   
        else:
            i += 1
            j += 1
    return i, j

nums = [2,7,11,15]
target = 6
print(twoSum(nums,target))