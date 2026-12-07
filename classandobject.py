# class car:
#     def __init__(self, brand, color):
#         self.brand = brand
#         self.color = color

#     def describe(self):
#         print(self.color, self.brand)

# car1 = car("Toyota", "red")
# car2 = car("Honda", "blue")
# car1.describe()
# car2.describe()
# print(car1.color)

class Human():
    def __init__(self, name, job, address):
        self.name = name
        self.job = job
        self.address = address

    def display(self):
        print("Name:", self.name)
        print("Job:", self.job)
        print("Address:", self.address)


person = Human("Tarzan", "Engineer", "Delhi")
person.display()

   