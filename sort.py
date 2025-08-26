# merge_sort
def merge_sort(arr):
    if len(arr) <= 1:
        return arr
    mid = len(arr)//2
    l_half = arr[:mid]
    r_half = arr[mid:]
    l_half = merge_sort(l_half)
    r_half = merge_sort(r_half)
    return merge(l_half, r_half)

def merge(left, right):
    new = []
    i, j = 0, 0

    while i < len(left) and j < len(right):
        if left[i] < right[j]:
            new.append(left[i])
            i += 1
        else:
            new.append(right[j]) 
            j += 1

    new.extend(left[i:]) 
    new.extend(right[j:])  
    return new

arr = [12, 3, 6, 4, 32]
print(merge_sort(arr))

 



# Bubble sort
# def bubble_sort(arr):
#     swap_count = 0
#     n = len(arr)
#     for i in range(n):
#         for j in range(n-i-1):
#            if arr[j]  > arr[j+1]:
#                arr[j], arr[j+1] = arr[j+1], arr[j]
#                swap_count += 1
#     print(swap_count)

# arr = [1,4, 9, 6]
# bubble_sort(arr)
# print(arr)




# def merge_sort(arr):
#     if len(arr) <= 1:
#         return arr
#     mid = len(arr) // 2
#     l_half = arr[:mid]
#     r_half = arr[mid:]
  
#     l_half = merge_sort(l_half)
#     r_half = merge_sort(r_half)
 
#     return merge(l_half, r_half)

# def merge(left, right):
#     new = []
#     i, j = 0, 0
#     while i < len(left) and j < len(right):
#         if left[i] < right[j]:
#             new.append(left[i])
#             i += 1
           
#         else:
#             new.append(right[j])
#             j += 1
          
#     new.extend(left[i:])
#     new.extend(right[j:])
#     return new

# arr = [12, 3, 6, 4, 32]
# sorted_arr = merge_sort(arr) 
# print("Sorted Array:", sorted_arr)




# sliding window approach
# arr = [2, 3, 10, 7, 5]
# k = 4
# curr = 0
# max_sum = 0
# sums = []

# for i in range(len(arr) - k + 1):
#     sum = 0
#     z = curr
#     for j in range(k):
#         sum += arr[z]
#         z += 1
#     sums.append(sum)
#     if max_sum < sum:
#         max_sum = sum
#     curr += 1   

# print(sum,max_sum)




# def selection_sort(arr):
#     n = len(arr)                         # Step 1
#     for i in range(n):                   # Step 2
#         min_idx = i 
#         print(min_idx)                     # Step 3
#         for j in range(i+1, n):          # Step 4
#             if arr[j] < arr[min_idx]:    # Step 5
#
#                 min_idx = j              # Step 6
#              
#         arr[i], arr[min_idx] = arr[min_idx], arr[i]  # Step 7
        

# arr = [29, 10, 14, 37, 13]
# selection_sort(arr)
# print(arr)


# def merge_sort(arr):
#     if len(arr) <= 1:
#         return arr
#     mid = len(arr)//2
#     l_half = arr[:mid]
#     r_half = arr[mid:]
#     l_half = merge_sort(l_half)
#     r_half = merge_sort(r_half)
#     return merge (l_half,r_half)

# def merge(left,right):
#     new = []
#     i,j = 0,0
#     while i < len(left) and j < len(right):
#         if left[i] < right[j]:
#             new.append(left[i])
#             i+=1
#         else:
#             new.append(right[j])
#             j+=1
#     new.extend(left[i:])
#     new.extend(right[j:])
#     return new
# arr = [2,4,5,6,4]
# sorted_arr = merge_sort(arr)
# print(sorted_arr)


# for i in range(1,5):
#     for j in range(1,i+1):
#         print(i, end="")
#     print()


# for i in range(5,0,-1):
#     for j in range(1,i+1):
#         print("*", end="")
#     print()



#Backtracking
# def fill(boxes):
#     if len(boxes)==2:
#         print(boxes)
#         return
#     fill(boxes+[0])
#     fill(boxes+[1])
# fill([])

