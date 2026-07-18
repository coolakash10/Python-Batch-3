# searching
# Linear search -> O(n)
# a = [1,2,3,4,5]

# for i in range(len(a)):
#     if a[i] == 3:
#         print("A is present")

# Binary search
# sorting - ascending/descending -> O(logn)
# a = [2,3,1,2,1]
# a = [3,2,2,1,1]

# search = 4
# n 
# n/2
# n/2/2 -
# left = 4
# right = 3

def binary_search(a, search):
    left, right = 0, len(a)-1

    while left<=right:
        mid = (left+right)//2
        if a[mid]==search:
            return mid
        elif a[mid] < search:
            left = mid+1
        elif a[mid] > search:
            right = mid-1
    return False

a = [1,2,3,4,6]
search = 5
print(binary_search(a, search))