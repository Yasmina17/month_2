class Streamer:
    def live(self):
        return ("Запускаю стрим! Подписывайтесь"
                " и ставьте лайки!")

    def earn(self):
        return "Заработал 500 донатов за 2 часа"

class TikToker:
    def live(self):
        return ("Снимаю трендовый тикток под"
                " песню месяца!")

    def viral(self):
        return ("Набрал 3 миллиона просмотров"
                " за сутки!")

class Mutant:
    def live(self):
        return ("Я... я свечусь в темноте..."
                " это мой вайб...")

    def superpower(self):
        return "Летаю и стреляю лазерами из глаз"

# GlowStreamer
# Главная роль персонажа - стримить. Поэтому Streamer стоит первым
# и метод live() береться оттуда. Если поменять родителей местами
# то возьмется у Mutant

class GlowStreamer(Streamer, Mutant):
    def ultimate_content(self):
        return (
            f"Супер-пупер стрим! Донаты: {self.earn()}"
            f" Бонус для подписчиков :). {self.superpower()}")

# ViralCyborg
# Главная роль - вирусные действия какие-то из-за viral в названии
# Поэтому первым стоит TikToker и метод live() будет браться от
# него. Если поменять местами род., то из Mutant

class ViralCyborg(TikToker, Mutant):
    def ultimate_content(self):
        return (
            f"Сегодня на хайпе ^-^ {self.viral()}"
            f" Моя суперсила - {self.superpower()}")

# DonateMage
# Главная роль - получать донаты, поэтому первый род. Streamer
# метод live() будет наследоваться из класса Streamer, но если
# поменять местами родителей то будет браться из TikToker

class DonateMage(Streamer, TikToker):
    def ultimate_content(self):
        return (
            f"Спасибо за донаты! {self.earn()}" 
            f" А теперь по трендам. {self.viral()}")

glow_67 = GlowStreamer()
cyborg3000 = ViralCyborg()
mage = DonateMage()

print("GlowStreamer's MRO:", GlowStreamer.mro())
print(glow_67.ultimate_content())
print(glow_67.live)
print()

print("ViralCyborg's MRO:", ViralCyborg.mro())
print(cyborg3000.ultimate_content())
print(cyborg3000.live)
print()

print("DonateMage's MRO:", DonateMage.mro())
print(mage.ultimate_content())
print(mage.live)
