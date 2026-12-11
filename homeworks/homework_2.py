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

class Classmate(Person):
    def __init__(self, name, birth_date, occupation, higher_education, group_name):
        super().__init__(name, birth_date, occupation, higher_education)
        self.group_name = group_name

    def introduce(self):
        super().introduce()
        print(f"I am classmate of Baitur I am from {self.group_name} group")

class Friend(Person):
    def __init__(self, name, birth_date, occupation, higher_education, group_name, hobby):
        super().__init__(name, birth_date, occupation, higher_education)
        self.group_name = group_name
        self.hobby = hobby

    def introduce(self):
        super().introduce()
        print(f"I am friend of Baitur, I am from {self.group_name} group and my hobby is {self.hobby}")

#доп задание №2
class BestFriend(Friend):
    def __init__(self, name, birth_date, occupation, higher_education, group_name, hobby, shared_memory):
        super().__init__(name, birth_date, occupation, higher_education, group_name, hobby)
        self.shared_memory = shared_memory

    def introduce(self):
        super().introduce()
        print(f"I am best friend of Baitur. Our shared memory is {self.shared_memory}")

person1 = Person("Baitur", "28/2/2007", "salesman", False)
person1.introduce()
classmate1 = Classmate("Nino", "19/10/2008", "student",
                       False, "D-89")
classmate1.introduce()
classmate2 = Classmate("Aliya", "8/6/2009", "programmist",
                       False, "A-57")
classmate2.introduce()
friend1 = Friend("Sam", "27/12/2006", "waiter", False,
                 "A-31", "robotics")
friend1.introduce()
friend2 = Friend("Natasha", "13/7/2007", "babysitter", False,
                 "T-58", "chess")
friend2.introduce()
best_friend1 = BestFriend("Alan", "17/1/2006", "businessman", False,
                          "D-89","football", "how our teacher used to scold us at school")
best_friend1.introduce()

#доп задание №1
people = [person1, classmate1, classmate2, friend1, friend2]
for person in people:
    person.introduce()
people.append(best_friend1)