# import math

# pi = 3  # A 'global' variable
# print("Global pi =", pi)

# def myfunc():
#     pi = 4  # A local variable
#     print("Pi in myfunc =", pi)

# myfunc()

# print("Global pi =", pi)
# print("Math pi = ", math.pi)

# x = 10
# def blah():
#     print(x)
#     y = 20
    
# blah()

# x = 10
# def blah():
#     global x
#     print("In blah, x =", x)
#     x = 20

# print("Initially, x =", x)
# blah()
# print("Post-blah, x =", x)

#max(1, 2, 3, -34, 453, 22)  

# def our_max(first, *rest):
#     biggest = first
#     for value in rest:
#         if value > biggest:
#             biggest = value
#     print ('biggest value ',biggest)
#     return biggest
    
# our_max(5, 4, 3, 2, 43, 2)  

def foo(x=42):    
	print(x)
	
def foo2(x, y=10, *z):    
	print(x, y, z)

print(foo(15))
print(foo(y=50))
print(foo(x=10))
print(foo2())
print(foo2(20))
print(foo2(20, 15))
print(foo2(10, 20, 30, 40, 50))

