class Hero:
    def __init__(self, name, level, health, strength):
        self.name = name
        self.level = level
        self.health = health
        self.strength = strength
    def greet(self):
        print(f'Привет, я {self.name}, мой уровень {self.level}')
    def attack(self):
        print(f'{self.name} наносит удар!')
        self.strength -= 1
    def rest(self):
        print(f'{self.name} отдыхает…')
        self.health += 1
achilles = Hero('Achilles', 15, 100, 25)
odysseus = Hero('Odysseus', 20, 100, 15)
achilles.greet()
achilles.attack()
achilles.rest()
print(f'Параметры {achilles.name}: сила = {achilles.strength}, здоровье = {achilles.health}')
odysseus.greet()
odysseus.attack()
odysseus.rest()
print(f'Параметры {odysseus.name}: сила = {odysseus.strength}, здоровье = {odysseus.health}')