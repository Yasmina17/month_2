class Animal:
    def __init__(self, name, age):
        self.__name = name
        self.__age = age

# геттеры для имени и возраста
    def get_name(self):
        return self.__name

    def get_age(self):
        return self.__age

# сеттеры
    def set_name(self, name):
        self.__name = name

    def set_age(self, age):
        self.__age = age

# метод
    def make_sound(self):
        print(f"животное издает звук")

# дочерние классы
class Dog(Animal):
    def make_sound(self):
        print("Гав!")

class Cat(Animal):
    def make_sound(self):
        print("Мяу!")

dog = Dog("Petr", 2)
cat = Cat("Mursik", 3)

#полиморфизм, геттеры, сеттеры
dog.make_sound()
cat.make_sound()

print(dog.get_name(), dog.get_age())
print(cat.get_name(), cat.get_age())

dog.set_name("Sam")
dog.set_age(5)
cat.set_name("lana")
cat.set_age(6)

print(dog.get_name(), dog.get_age())
print(cat.get_name(), cat.get_age())




