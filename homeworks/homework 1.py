class Person:
    def __init__(self, name, birth_date, occupation, higher_education):
        self.name = name
        self.birth_date = birth_date
        self.occupation = occupation
        self.higher_education = higher_education

    def introduce(self):
        print(f"Hello, my name is {self.name}, I was born on {self.birth_date}." 
              f" I work as a {self.occupation}")
        print(f"Higher education: {self.higher_education}")

person1 = Person("John", "19/10/1989", "professor" , True)
person2 = Person("Anna", "12/05/2000", "doctor", True )
person3 = Person("Steve", "7/7/2007", "student", False)
person1.introduce()
person2.introduce()
person3.introduce()