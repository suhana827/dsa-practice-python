#  Write a function to check if a number is present in a list using linear search.

# def linear_search():
#     for i in range(len(nums)):
#         if nums[i] == target:
#             return nums[i],i
#     return - 1 
# nums = [2,4,32,6]
# target = 32  
# print(linear_search())


# Write a program to count how many times a target number appears in a list using linear search.

# def linear_search():
#     nums = [2,9,5,4,5,1,5]
#     target = 5
#     count = 0
#     for i in range(len(nums)):
#         if nums[i] == target:
#             count += 1
#     return nums[i], count
        
# print(linear_search())



#  Given a list of strings, write a linear search function to find the position of a given name. If not found, return -1.

# def linear_search():
#   string = ["suhana","lucky","kareena","komal"]
#   target = "komal"
#   for i in range(len(string)):
#     if string[i] == "komal":
#        return i
#   return "-1" 

# print(linear_search())


# Binary Search Questions



# Q: Write a function that performs binary search on a sorted list of numbers and returns the index of the target.

# nums = [2,3,4,5,6,7,8,9]
# target = 7
# low = 0
# end = len(nums)-1
# while low <= end:
#     mid = (low + end)//2
#     if nums[mid] == target:
#         print(mid)
#         break
#     elif nums[mid] < target:
#         low = mid + 1
#     else:
#         end = mid - 1


# Q: Given a sorted list of even numbers, use binary search to find whether a given number exists in the list or not. Return True or False.
# def binary_search(nums, target):
#     low = 0
#     end = len(nums) - 1
#     count = 0

#     while low <= end:
#         mid = (low + end) // 2
#         if nums[mid] == target:
#             count += 1
#             return nums[mid], count
#         elif nums[mid] < target:
#             low = mid + 1
#         else:
#             end = mid - 1

#     return False

# Sample input
# nums = [2, 4, 6, 8, 10]
# target = 10

# print(binary_search(nums, target))




# Modify the binary search function to return all indices where the target number appears if the list contains duplicates.

    
   
# def reverse_string():
#     word = "suhana"
#     left = 0
#     right = len(word)-1
#     while left < right:
#         m = word(len(right)-1) + word[left]
#         if word == m:
#             return len(m)-1
#         left += 1
#         right -= 1
# print(reverse_string()) 





# arr = [2,3,8,10,10]
# k = 4
# curr = 0
# max = 0
# sums = []
# for i in range((len(arr))-k+1):
#     sum = 0
#     z = curr
#     for j in range(k):
#         sum += arr[z]
#         z += 1
#     sums.append(sum)
#     if max < sum:
#         max = sum
#     curr += 1

# print(sums,max)




# def reverse_string():
#     reversed_str = ""
#     for i in range(len(name)):
#         reversed_str = name[i] + reversed_str
#     return reversed_str
# name = "suhana"
# print(reverse_string())




# arr = [-2,-7,4,1,-1,5,4]
# def kadane_algo(arr):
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
# print(kadane_algo(arr))