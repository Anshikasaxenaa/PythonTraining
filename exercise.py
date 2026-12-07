# n=1
# def f():
#     global n
#     n += 1
# f()
# print(n)

# y = 7
# def f():
#     y = 5
# f()
# print(y)

# a = 2
# def f():
#     global a
# print(a)


# def outer():
#     z = 10
#     def inner():
#         nonlocal z
#         z= 20
#         print("Inner:", z)

#     inner()
#     print("Outer:", z )

# a = 5
# def f():
#       a = 10
#       print(a)
# f()
# print(a)


# total = 0
# def add(n):
#       global total
#       total = total+n
# add(5)
# print(total)

def outer():
    n=1
    def inner():
        nonlocal n 
        n = n*3
    inner()
    inner()
    return n
print(outer())

