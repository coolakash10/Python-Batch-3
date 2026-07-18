# data 
# data structure

# system design
# Server

# google meet fronend website -> my personal laptop

# data center -> server

# TCP/ UDP

# TCP -> 4 way handshake

# API - 

# a,b,c


# a- processing start
# list = [b,c]
# a = []
# for i in range(3):
#     a.append(i)

# a.append('Hello')
# print(a)
# # for data in a:
# #     print(data)

# print(a[-1])

#  [0, 1, 2, 'Hello']
# - 0  1  2   3 - left to right
# - -4 -3 -2  -1 - right to left

# a= [0, 1, 2, 'Hello']
# print(a[-2])

# a= []

# print(dir(a))

# a = [1,2,3,4,5]
# print(a)
# print(a.append(6))
# print(a)

# a.remove(6)
# print(a)

# a.insert(1, 10)
# print(a)

# print(a.pop())
# print(a)

# a.sort()
# print(a)

# print(a.reverse())
# print(a)

# print(a[0:5:3])

# write a program to take a input from user
# , indicating the number of elements in list, 
# then take all elements one by one


n = int(input("Enter a number: "))
a = []

for i in range(n):
    x = int(input("Enter new number: "))
    a.append(x)

print(a)
