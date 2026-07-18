# for i in range(n): n
#     print("HEY") 1
# = n*1 = n = O(n)

# for i in range(m): m
#     print("HEY") 1
#     if i<10: 1
#         print("HELLO") 1
# = m*(1+(1*1)) = m*(2) = m*1 = m = O(m)

# for i in range(n): n 
#     for j in range(m): m
#         print("HELLO") 1
# = n*(m*1) = n*m = O(n*m)

# for i in range(n): n
#     for j in range(m): m
#         print("HEY") 1
#     for k in range(l): l
#         print("HELLO") 1
# = n * ((m*1) + (l*1)) = n*(m+l) = O(n*(m+l))

# for i in range(n): n
#     for j in range(n): n
#         print("HEY") 1
# = n*(n*1) = n*n = n^2 = O(n^2)

# Dictionary
# input -> hash function -> hash index -> hash table

# [1,2,3,4,5,6,7,8,9]
# for i in range(n): n
#     if i == 9: 1
#         print ("9 is present") 1
# # O(n)

# akash.londhe -> hash function -> hash index (0-10) -7 -> hashtable = O(1)
# a = [1,2,3]
# print(a[1])
# b = (123,232,21)
# # print(b[1])
# d = {1:"HII", 2:"HI"}
# print(d[2])
# print(d.pop(1))
# print(d)
# print(d.get(1))
# print(d.items())
# print(d.keys())
# print(d.values())

# set -> values -> hash function -> hash index -> hash table
a = [1,2,3]
b = (123,232,21)
d = {1:"HII", 2:"HI"}
s = {1,2,3,4}
# p = set()
# p.add(1)
# p.add(2)
# p.add(3)
# p.add(4)
# s.add(5)
# s.add(1)
# s.add(1)
# s.add(1)
# s.add(1)
# s.add(1)
# # print(s, p)
# print(s)

# a.append(1)
# a.append(1)
# a.append(1)
# a.append(1)
# a.append(1)
# print(a)
# s = {1,2,3,2,3,1,"GHJ","SFSGH",222,111}
# print(s)

# basic h/w
# keywords
# variables
# data types
# operators
# Indentation/Syntax
# if/else
# for
# while
# break
# pass
# continue
# list
# set
# tuple
# dictionary
# space/time compelxity
# encryption/hashing

# hash function
# break
# print("HELLL")
# break
# if i=10:
#     break

# for i in range(10):
#     if i==5:
#         break
#     print("HELLO")

# How to calculate space complexity
# a = [1,2,3,4,5,6,7] = 7*4 = 28 bytes 
# a = [1,2,3,4....n]  = n*4 = 4n = O(n) 
# a = ['a','b','c'....n]  = n*1 = 1n = O(n) 

# hash function

# function
# function take arguments, return some value
# reusabble block of code

# def fun(a,b):
#     n = int(input("enter number: "))
#     print(n*n)

# fun(1,2)
# fun()
# fun()
# fun()
# fun()

# hash function

# def hash_function(value):
#     hash_index = int(value + 1)
#     return hash_index

# index = hash_function("akash.londhe")
# store_hash_table("akash.londhe", index)

# OOP 