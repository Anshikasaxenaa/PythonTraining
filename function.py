# nested function 
# def counter():
#     msg = "Hi"
#     def inner():
#         print(msg)
#     inner()
# counter


# LEGB - local enclosing global built in

x = "global"

def counter():
    x="enclosing"
    def inner():
        x = "local"
        print(x)
    inner()
    print(x)

counter()
print(x)
print(len("Python"))