# методы, классы.
# initialize - конструктор, инициализатор

class Car:
      def __init__(self, marka, color):
          self.destination = 0
          self.marka = marka
          self.color = color

      def drive_to (self, destination):
        self.destination = destination
        print(f"car {self.marka} driving to {destination}")

      def change_color(self, new_color):
          print(f"car {self.marka} changed color to {new_color}")

if __name__ == '__main__':
  car1 = Car("BMW", "black")
  car2 = Car("Audi", "silver")
  car1.drive_to("Tokmok")
  car2.change_color("red")
  print(f"Car 1: {car1.marka}, {car1.color}")
  print(f'Car 2: {car2.marka}, {car2.color}')
  print(car1.marka, car2.marka, car1.color, car2.color)
  car2.horse_power = 100 #так лучше не делать
  print(f"Car 2: {car2.marka}, {car2.horse_power}")

# class GameCharacter:
#     def __init__(self, name, age, gender, height, energy):
#         self.name = name
#         self.age = age
#         self.gender = gender
#         self.height = height
#         self.energy = energy
#
#     if energy > 100
#
#
#
# game_character1 = GameCharacter("Norman", "23", "male", 180, 3000)
# game_character2 = GameCharacter("Nino", "45", "male", 205, 2400)
# print(game_character1.name, game_character1.age, game_character1.gender, game_character1.height)
# print(game_character2.name, game_character2.age, game_character2.gender, game_character2.height)





