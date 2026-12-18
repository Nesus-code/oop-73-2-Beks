class Hero:
    def __init__(self, name, level, health, strength):
        self.name = name
        self.level = level
        self.health = health
        self.strength = strength
    def greet(self):
        print(f'Привет мое имя {self.name}, мой уровень {self.level}')
    def attack(self):
        print(f'{self.name} наносит удар')
    def rest(self):
        self.health += 10
        print(f'{self.name} Отдыхает, востанавливает здоровье. Здоровье: {self.health}')
class Warrior(Hero):
    def __init__(self, name, level, health, strength, stamina):
        super().__init__(name, level, health, strength,)
        self.stamina = stamina
    def attack(self):
        print('Войн атакует мечом')
class Mage(Hero):
    def __init__(self, name, level, health, strength, mana):
        super().__init__(name, level, health, strength)
        self.mana = mana
    def attack(self):
        print('кастует заклинание')
class Assassin(Hero):
    def __init__(self, name, level, health, strength, stealth):
        super().__init__(name, level, health, strength,)
        self.stealth = stealth
    def attack(self):
        print('Ассасин атакует из-под тишка!')
warrior = Warrior('Тор', level=1, health=120, strength=25, stamina=100)
mage = Mage('Гэндальф', level=1, health=80, strength=10, mana=150)
assassin = Assassin('Альтаир', level=1, health=95, strength=20, stealth=90)

# heroes = [warrior, mage, assassin]
# for hero in heroes:
#     hero.greet()
#     hero.attack()
warrior.greet()
warrior.attack()
warrior.rest()
