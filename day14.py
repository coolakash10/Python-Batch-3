# DSA

# arrays-list
# set
# hash map - dictionary
# Recursion
# linkedlist
# stack
# queues
# Linear Search
# Binary Search
# breadth first search 
# depth first search
# Bubble Sort
# Insertion Sort
# Selection Sort
# Merge Sort
# Quick Sort
# Heap Sort
# Radix Sort
# tree
#     binary tree
#     plain tree
# graph
# Heap
# Job - 


# Recursion


# def fun():
#     print("hello")
#     fun()

# fun()

# print("Hello")
# fun()
#     print("Hello")
#     fun()
#         print("Hello")
#         fun()

# RAM -> 12gb 

# []

# if i==2:
#     pass
# print("HELLO")

# def fun(i):
#     if i==3:
#         return 
#     print(i, "hello")
#     fun(i+1)
#     print(i, "HEY")

# fun(0)
# print("END")

# sum of first 10 numbers
# Sum = 0
# for i in range(1, 11):
#     Sum += i
# print(Sum)
# i = 0
#     i= 1
#         i = 2

# Sum = 0
# def fun(i):
#     global Sum
#     if i==11:
#         return
#     Sum += i
#     fun(i+1)

# def fun(i):
#     if i==5:
#         return 0
#     return i+fun(i+1) 
# print(10)

# 10

# stack and queue

# [1,2,3,4,5,6,7]
# stack - last input -> first out - LIFO
# queue - first input -> first out - FIFO

# a  = []
# for i in range(5):
#     x = int(input("Enter number"))
#     a.append(x)
#     print(a)

# print(a.pop(), a)
from collections import deque
q = deque()
for i in range(5):
    x = int(input("Enter number"))
    q.append(x)
    print(q)
print(q)
f = q.pop()
print(f, q)

# from test import fun
# fun()
# deque -> double side queue