#инкапсуляция - сокрытие
#  class BankAccount:
#      def __init__(self, name, balance, secret_code):
#          self._name = name
#          self.__balance = balance
#          self.__secret_code = None
#          self.set_secret_code(secret_code)
#
#      def get_balance(self):
#          return self.__balance
#
#      #геттер
#      def get_secret_code(self):
#          return self.__secret_code
#
#      #сеттер
#      def set_secret_code(self, new_secret_code):
#          if len(new_secret_code) < 6:
#              # print("Invalid secret code")
#              raise ValueError("The secret code must be at least 6 characters long.")
#          self.__secret_code = new_secret_code
#
#       @property
#       def balance(self)
#              return self.__balance
#
# my_account = BankAccount("Yasmina", 10000, "gmynff")
# print(my_account._name, my_account.__balance(), my_account.__secret_code()) ТАК НЕЛЬЗЯ!!!
# name mangling - искажение имени
# my_account.__balance = -1000  #так не делать!!! Сокрытые атрибуты не меняются
# my_account._name = "Alice"
# print(my_account.__dict__)
# print(my_account._name, my_account.__balance)
# print(my_account.get_balance)
# print(my_account.get_secret_code())
# my_account.set_secret_code("wyrtnnw")
# print(my_account.get_secret_code())
# print(my_account.balance)
