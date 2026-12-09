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

# class Human():
#     def __init__(self, name, job, address):
#         self.name = name
#         self.job = job
#         self.address = address

#     def display(self):
#         print("Name:", self.name)
#         print("Job:", self.job)
#         print("Address:", self.address)

#     def __del__(self):
#         print(f"{self.name} object deleted")

# person = Human("Tarzan", "Engineer", "Delhi")
# person.display()

# print("Has name attribute:", hasattr(person, "name"))
# print("Has age attribute:", hasattr(person, "age"))

# del person


# class Car:
#     def __init__(self, mode, brand, fuel_type, price):
#         self.mode = mode
#         self.brand = brand
#         self.fuel_type = fuel_type
#         self.price = price

#     def display_car_details(self):
#         print("Mode:", self.mode)
#         print("Brand:", self.brand)
#         print("Fuel type:", self.fuel_type)
#         print("Price:", self.price)

#     def calculate_discounted_price(self, discount_percent):
#         return self.price - (self.price * discount_percent / 100)


# car = Car("911", "Porche", "Petrol", 79999)
# car.display_car_details()
# print("Price after 10% discount:", car.calculate_discounted_price(10))


print("\nSingle inheritance:")


class OOPPillars:
    def pillar_feature(self):
        print("Inherited feature from OOPPillars")


class SingleChild(OOPPillars):
    def child_feature(self):
        print("Feature from the child")


single_child = SingleChild()
single_child.pillar_feature()
single_child.child_feature()


print("\nMultiple inheritance:")


class Father:
    def father_feature(self):
        print("Feature from Father")


class Mother:
    def mother_feature(self):
        print("Feature from Mother")


class MultipleChild(Father, Mother, OOPPillars):
    pass


multiple_child = MultipleChild()
multiple_child.father_feature()
multiple_child.mother_feature()
multiple_child.pillar_feature()


print("\nMultilevel inheritance:")


class Grandparent(OOPPillars):
    def grandparent_feature(self):
        print("Feature from the grandparent")


class Parent(Grandparent):
    def parent_feature(self):
        print("Feature from the parent")


class Grandchild(Parent):
    def child_feature(self):
        print("Feature from the child")


grandchild = Grandchild()
grandchild.pillar_feature()
grandchild.grandparent_feature()
grandchild.parent_feature()
grandchild.child_feature()


print("\nHierarchical inheritance:")


class HierarchicalParent(OOPPillars):
    def parent_feature(self):
        print("Feature shared by both children")


class FirstChild(HierarchicalParent):
    def first_child_feature(self):
        print("Feature from the first child")


class SecondChild(HierarchicalParent):
    def second_child_feature(self):
        print("Feature from the second child")


first_child = FirstChild()
second_child = SecondChild()
first_child.pillar_feature()
first_child.parent_feature()
first_child.first_child_feature()
second_child.pillar_feature()
second_child.parent_feature()
second_child.second_child_feature()


print("\nHybrid inheritance:")


class HybridBase(OOPPillars):
    def base_feature(self):
        print("Feature from the common base")


class HybridLeft(HybridBase):
    def left_feature(self):
        print("Feature from the left branch")


class HybridRight(HybridBase):
    def right_feature(self):
        print("Feature from the right branch")


class HybridChild(HybridLeft, HybridRight):
    def child_feature(self):
        print("Feature from the child")


hybrid_child = HybridChild()
hybrid_child.pillar_feature()
hybrid_child.base_feature()
hybrid_child.left_feature()
hybrid_child.right_feature()
hybrid_child.child_feature()