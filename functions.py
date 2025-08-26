# def num_factor(i,n,product):
#     if i > n:
#         return product
#     return num_factor(i + 1, n, product * i)


# print(num_factor(1,5,1))

# T = int(input())
# for j in range(T):
     
#     N = int(input())

#     i = 1
#     even = 0
#     odd = 0
#     while  N <= 100:
#         if i % N == 0:
#             even = even + 1
#         elif i % N != 0:
#             odd = odd + 1
#             break
#             i += 1
            
        
#     print(odd , even)