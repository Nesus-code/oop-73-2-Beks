from abc import ABC, abstractmethod
class Hero(ABC):
    def __init__(self, name, lvl, hp):
        self.name = name
        self.lvl = lvl
        self.hp = hp
    @abstractmethod
    def action(self):
        return self.name + ' готов к бою!'
class MageHero(Hero):
    def __init__(self, name, lvl, hp, mp):
        super().__init__(name, lvl, hp)
        self.mp = mp
    def action(self):
        return 'Маг ' + self.name + ' кастует заклинание! MP: ' + (self.mp)
class WarriorHero(MageHero):
    def __init__(self, name, lvl, hp, mp=0):
        super().__init__(name, lvl, hp, mp)
    def action(self):
        return 'Воин ' + self.name + ' рубит мечом! Уровень: ' + (self.lvl)
class BankAccount:
    bank_name = 'Simba'
    def __init__(self, hero, balance, password):
        self.hero = hero
        self._balance = balance
        self.__password = password
    def login(self, password):
        return self.__password == password
    @property
    def full_info(self):
        return 'Герой: ' + self.hero.name + ', уровень: ' + str(self.hero.lvl) + ', HP: ' + str(self.hero.hp) + ', баланс: ' + str(self._balance) + ' SOM'
    def get_bank_name(self):
        return self.bank_name
    def bonus_for_level(self):
        return self.hero.lvl * 10
    def __str__(self):
        return self.hero.name + ' | Баланс: ' + (self._balance) + ' SOM'
    def __add__(self, other):
        if type(self.hero) is not type(other.hero):
            print('Ошибка: Нельзя сложить счета героев разных классов!')
            return None
        return self._balance + other._balance
    def __eq__(self, other):
        return (type(self.hero) is type(other.hero)) and (self.hero.lvl == other.hero.lvl)
mage1 = MageHero('Odysseus', 50, 100, 150)
mage2 = MageHero('Agamemnon', 50, 120, 200)
warrior1 = WarriorHero('Achilles', 50, 100)
print(mage1.action())
print(warrior1.action())
acc1 = BankAccount(mage1, 5000, '111')
acc2 = BankAccount(mage2, 3000, '222')
acc3 = BankAccount(warrior1, 4000, '333')
print(acc1)
print(acc2)
print('Банк:', acc1.get_bank_name())
print('Бонус за уровень:', acc1.bonus_for_level(), 'SOM')
print('=== Проверка __add__ ===')
print('Сумма счетов двух магов:', acc1 + acc2)
print('Сумма мага и воина:', acc1 + acc3)
print('=== Проверка __eq__ ===')
print('Mage1 == Mage2 ?', acc1 == acc2)
print('Mage1 == Warrior ?', acc1 == acc3)
# немного переписал код до 12, выходят ошибки не смог исправить сдаю какой есть