TRIP_COST = 20

class TransportCard:
    def __init__(self, owner):
        self.__owner = owner
        self.__balance = 0

    def get_owner(self):
        return self.__owner

    def get_balance(self):
        return self.__balance

    def add_money(self, amount):
        if amount <= 0:
            raise ValueError("Сумма должна быть больше нуля")
        self.__balance += amount

    def pay_for_trip(self):
        if self.__balance >= TRIP_COST:
            self.__balance -= TRIP_COST
        elif self.__balance < TRIP_COST:
            raise ValueError("Не достаточно средств, пополните баланс до 20сомов")

card1 = TransportCard("Alexander")
card2 = TransportCard("Victoria")
card1.add_money(100)
card2.add_money(35)
card1.pay_for_trip()
card1.pay_for_trip()
card2.pay_for_trip()
print(card1.get_owner(), card1.get_balance())
print(card2.get_owner(), card2.get_balance())

try:
    card2.pay_for_trip()
except ValueError as error:
    print(error)

try:
    card1.add_money(-20)
except ValueError:
    print("Неверная сумма. Повторите попытку!")
