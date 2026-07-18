# OOP
# Object Oriented Programming
# Procedure Oriented Programming
# Functional Oriented Programming

# a = 10
# print(a)

# def square(a):
#     return a*a

# print(square(2))

# Object Oriented:

# class Headphone:
#     a = 10
#     def cost(self):
#         return self.a

# boat_headphone = Headphone()
# print(boat_headphone.a)
# print(boat_headphone.cost())

# jbl_headphone = Headphone()
# print(jbl_headphone.a)


# class Royal350:
#     engine = 'x'
#     exhaust = 'y'
#     color = 'white'
#     def __init__(self):
#         pass
    # def __init__(self, color):
    #     print(self.engine)
    #     print(self.color)
    #     self.color = color
        

# hunter = Royal350()

# print(hunter.exhaust)
# print(hunter.color)

# pillars of OOP:
# abstraction polymorphism inheritance encapsulation
# abstraction: hiding from user 
# encapsulation: enclosing everything into a single 
# inheritance: reusability
# polymorphism:
#     overloading
#     overriding

# area(l)
# area(l,b,h)

# def area(l):
#     return l*l

# def area(l, b=0, h=0):
#     return (l+b+h)/2

# print("area of square: ", area(2))
# print("area of triangle: ", area(2,3,4))

# class 
# multilevel, multiple, hierarchial
class A:
    a = 10
    def my_name(self):
        print("my name is akash")

class B(A):
    def my_name(self):
        print("Hi, my name is akash")
    pass

class C(B):
    pass

d = C()
# d.my_name()
# d.my_name()
# c = B()
# c.my_name()
# print(c.a)