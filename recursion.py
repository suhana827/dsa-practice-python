# print number from 1 to N

# def num_print(i,n):
#     if i > n:
#         return -1
#     print(i)
#     num_print(i + 1,n)

# num_print(1,5)


# print number from N to 1     
# def num_print(n):
#     if n == 0:
#         return
#     print(n)
#     num_print(n - 1)

# num_print(5)



# print sum of N natural numbers
# def num_sum(n):
#     if n == 0:
#         return 0
#     return n + num_sum(n-1)

# print(num_sum(4))


#  Factorial of a number
# def num_p(n):
#     if n == 0:
#         return 1
#     return n * num_p(n-1)

# print(num_p(3))



def num_p(n,m):
    if n == 0:
        return 1
    return m*num_p(n-1,m)

print(num_p(2,3))



# def fill(boxes):
#     if len(boxes) == 2:
#         print(boxes)
#         return

#     fill(boxes + [0])  # try 0
#     fill(boxes + [1])  # try 1

# fill([])





