# #  Linked list
# elements are linked to each other

# linkedlist 1 -> 2 -> 3 -> 4 
# list = [1,2,3,4]

# linkedlist vs list/array
# LL -> faster then array
# LL -> Dynamic elements
# LL -> Faster insertion and deletion (node)

# [1,2,3,5] -> LL

# [1,2,3,4] -> searching (list)

# l = [1,2,3,4]
# l = [2,3,4]

# [100,102,104,106]
# deletion -> O(n)

# SLL -> (1, 102) -> (2, 220) -> (4, None)
# deletion -> O(1)
#  Single linkedlist
class Node:
    def __init__(self, value, next_addr):
        self.value = value
        self.next = next_addr
a = Node(1, None)
b = Node(2, None)
c = Node(3, None)
a.next = b
b.next = c

print(id(a), id(b), id(c))
print(id(a.next), id(b.next), c.next)

# a.next -> b.next -> c
# a.next -> c
a.next = c
print(id(a.next), c.next)
a = [1,2,3,4]
print(id(a[0]), id(a[1]), id(a[2]), id(a[3]))

#  Double linkedlist
# DLL -> (None, 1, 102) -> (100, 2, 220) -> (102, 4, None)
# class Node:
#     def __init__(self, value, prev_addr=None, next_addr=None):
#         self.prev_addr = prev_addr
#         self.value = value
#         self.next = next_addr

# a = Node(1)
# b = Node(2)
# c = Node(3)
# a.next = b
# b.next = c
# b.prev = a
# c.prev = b