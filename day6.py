# # list
# a = [1,2,3,"H"] = 3*4 + 1 = 13 #= 32bits, 64bits = 4byte, 8 byte
# b = [1,2,3,4] = 4*4 = 16
# # 1 bit = 1/0
# # 1 byte = 8 bits
# # 1 kb = 1024 bytes
# # 1 mb = 1024 kb
# # 1 gb = 1024 mb
# b = [1,2,3,4]
# print(a)
# int = 4bytes
# char = 1byte
# float = 8bytes
# boolean = 1 byte
# a.append("Hey")
# print(a)

# a.remove(2)
# print(a)

# print(a[3])

# # tuple
# a = (1,2,3,"HELLO")
# print(a)

# print(a[3])

# a = [1,2,3,"HEHL",5,"BCD"] # = 4*4 + 7*1 = 16 + 7 =23 
# a.append("c") = 24
# a.append("ABC") = 27

# 100 (100-124 = a) 124


# dictionary

# encryption/hash

# encryption
#    Akash 
#      +1
#    Blbti
#      -1
#    Akash

# hash -> hash index
# input -> hash function -> hash index -> hash table

# 10 (+1) -> 11
# Big-O
a = [1,2,3,4,7,6...n] #= O(1*n) = O(n)
# check whether 5 is in list or not
# consider, element that we need to search is at 10000 position = O(n*(1+1+1)) = O(n*3) = O(n*1) = O(n)
# for i in range(len(a)):
#     if a[i]==5: #= O(1)
#         print("Hey 5 is in the list") 
#         break #O(1)

# for i in range(n):  # n
#     if <cond>: # 1
#         pass # 1
#     if <cond>: #1
#         pass #1

# n*((1*1) +(1*1)) = n(1 + 1) = 2n = n

# for i in range(n*m): #n*m
#     if <cond>: # 1
#         a = 1 # 1
#         b = 2 # 1
# = (n*m) * (1 * (1+1)) = (n*m) * (1*2) = (n*m) * 2 = n*m


# for i in range(n+m): # n+m
#     if <cond>: # 1
#         a = 1 # 1
#     for j in range(n*m): # n*m
#         b = 1 # 1

# (n+m) * ((1*1) + (n*m*1))
# (n+m) * (1 + n*m)
#  = O((n+m) * (n*m))


# for i in range(n+m): # n+m

#     for j in range(n*m): # n*m

# (n+m)*(n*m)