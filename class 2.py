#наследование
#родительский класс, суперкласс, предок
class Car:
      def __init__(self, marka, color):
          self.marka = marka
          self.color = color

      def drive_to(self, destination):
         print(f"car {self.marka} driving to {destination}")

      def change_color(self, new_color):
          print(f"car {self.marka} changed color to {new_color}")

#дочерние классы, потомки, подклассы
class ElectroCar(Car):
      def __init__(self, marka, color, battery = 0):
          super().__init__(marka, color)
          self.battery = battery

#переопределение
      def drive_to(self, destination):
          if self.battery > 10:
              self.battery -= 10
              print(f"car {self.marka} driving to {destination}")
          #super().drive_to(destination)
          else:
              print(f"мало заряда не могу поехать в {destination}")

# новый метод
      def charge_battery(self):
          print("идет заряд...")
          self.battery = 100


class SportCar(Car):
     pass

tesla = ElectroCar("Tesla", "blue")
print(tesla.marka, tesla.color, tesla.battery)
tesla.drive_to("Bishkek")
tesla.charge_battery()
tesla.drive_to("Bishkek")

#полиморфизм
car1 = Car("Mercedes", "black")
car2 = Car("Audi", "silver")
ferrari = SportCar("Ferrari", "red")
car1.drive_to("Tokmok")
car2.change_color("red")
print(f"Car 1: {car1.marka}, {car1.color}")
print(f'Car 2: {car2.marka}, {car2.color}')
print(car1.marka, car2.marka, car1.color, car2.color)
ferrari.drive_to(destination="Karakol")

vehicles = [car1, car2, ferrari, car2]
for v in vehicles:
    v.drive_to("Karakol")


