from abc import ABC, abstractmethod
class Hero(ABC):
    def __init__(self, name, level, health, strength):
        self.name = name
        self.level = level
        self.__health = health
        self.strength = strength
    def greet(self):
        print('Привет, я' + self.name + 'мой уровень' + (self.level))
    def rest(self):
        print(self.name + 'отдыхает')
        self.__health += 1
    @abstractmethod
    def attack(self):
        pass
class Warrior(Hero):
    def attack(self):
        print(self.name + 'атакует мечом')
class Mage(Hero):
    def attack(self):
        print(self.name + 'использует магию')
class Assassin(Hero):
    def attack(self):
        print(self.name + 'атакует из-под тишка')
warrior1 = Warrior('Achilles', 50, 100, 90)
mage1 = Mage('Odysseus', 45, 80, 100)
assassin1 = Assassin('Agamemnon', 40, 90, 85)
print('Воин')
warrior1.greet()
warrior1.attack()
warrior1.rest()
print('Маг')
mage1.greet()
mage1.attack()
mage1.rest()
print('Ассасин')
assassin1.greet()
assassin1.attack()
assassin1.rest()
