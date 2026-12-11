# переменные класса

class Visitor:
    #атрибуты класса
    organisation_name = "Geeks"
    counter = 0
    def __init__(self, name):
        if Visitor.validate_name(name):
            raise ValueError("имя не должно быть пустым")
        self.name = name
        Visitor.counter += 1

    def introduce(self):
        print(f"Hello my name is {self.name},"
              f"I have visited {Visitor.organisation_name}.")

    @classmethod
    def get_counter(cls, smth):
        return cls.counter

    #альтернативный конструктор
    @classmethod
    def from_text(cls, text):
        return Visitor(text.strip())

    @staticmethod
    def validate_name(name):
        if name.strip():
           return True #строка name не прошла проверку
        return False #строка name прошла проверку

igor = Visitor("Igor")
almaz = Visitor.from_text("   Almaz   ")
print(Visitor.counter)
print(almaz.name == almaz.name.strip())
almaz.introduce()
print(Visitor.get_counter("hi"))
