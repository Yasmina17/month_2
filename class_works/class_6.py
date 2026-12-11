# # Множественное наследование
# class Flying:
#     def fly(self):
#         print("умею летать")
#
# class Swimming:
#     def swim(self):
#         print("умею плавать")
#
# class Duck(Flying, Swimming):
#     pass
#
# donald = Duck()
# donald.fly()
# donald.swim()
#
# # миксин
# class InfoMixin:
#     def show_info(self):
#         print(self.get_info())
#
# class ObjectWithName:
#     def __init__(self, name):
#         self.name = name
#
# class Product(InfoMixin, ObjectWithName):
#     def get_info(self):
#         return f"Товар: {self.name}"
#
# class Room(InfoMixin, ObjectWithName):
#     def get_info(self):
#         return f"Помещение: {self.name}"
#
# Product("jacket").show_info()
# Room("Аудитория 4/3").show_info()

class Animal:
    def move(self):
        print('Animal is moving')

class Flying(Animal):
    pass
    def move(self):
        print('Animal is flying')
        super().move()

class Swimming(Animal):
    pass
    def move(self):
        print('Animal is swimming')
        super().move()

class Duck(Swimming, Flying):
    def move(self):
        print('Duck is flying and swimming')
        super().move()

donald = Duck()
donald.move()

# MRO - method resolution order - порядок поиска метода
print(Duck.mro())
print(Duck.__mro__)
donald = Duck()
fish = Swimming()
fish.move()
print(Swimming.mro())
donald.move()

