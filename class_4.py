from abc import ABC, abstractmethod

#Aбстракция

#абстрактный класс
class Notification(ABC):
    @abstractmethod
    def send(self, message):
        pass

# конкретные
class TelegramNotification(Notification):
    def test(self):
        pass

    def send(self, message):
        print(f"From Telegram : {message}")

class EmailNotification(Notification):
    def test2(self):
        pass

    def send(self, message):
        print(f"From Email : {message}")

# noti1 = Notification()
# noti1.send("hello")

tg_noti1 = TelegramNotification()
tg_noti1.send("hello")
email_noti1 = EmailNotification()
email_noti1.send("hi")
for nt in (tg_noti1, email_noti1):
    try:
       nt.send("What's up?")
    except TypeError as e:
        print(e)




