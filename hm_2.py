import random
class Hero:
    def __init__(self, name: str, level: int, health: int, strength: int):
        self.name = name
        self.level = level
        self.health = health
        self.strength = strength
    def greet(self):
        print(f'Привет! Я герой {self.name}, уровень {self.level}.')
    def attack(self):
        print(f'{self.name} наносит удар!')
    def rest(self):
        self.health += 10
        print(f'{self.name} отдыхает и восстанавливает здоровье. Здоровье: {self.health}')
class Warrior(Hero):
    def __init__(self, name: str, level: int, health: int, strength: int, stamina: int):
        super().__init__(name, level, health, strength)
        self.stamina = stamina
    def attack(self):
        print('Воин атакует мечом!')
class Mage(Hero):
    def __init__(self, name: str, level: int, health: int, strength: int, mana: int):
        super().__init__(name, level, health, strength)
        self.mana = mana
    def attack(self):
        print('Маг кастует заклинание!')
class Assassin(Hero):
    def __init__(self, name: str, level: int, health: int, strength: int, stealth: int):
        super().__init__(name, level, health, strength)
        self.stealth = stealth
    def attack(self):
        print('Ассасин атакует из-под тишка!')
warrior = Warrior('Тор', level=1, health=120, strength=25, stamina=100)
mage = Mage('Гэндальф', level=1, health=80, strength=10, mana=150)
assassin = Assassin('Альтаир', level=1, health=95, strength=20, stealth=90)
heroes = {'Warrior': warrior,
    'Mage': mage,
    'Assassin': assassin,}
choice = input('Выберите героя: Warrior / Mage / Assassin: ').strip().capitalize()
if choice not in heroes:
    print('Неверный выбор! Введите Warrior, Mage или Assassin.')
else:
    player_hero = heroes[choice]
    enemy_name = random.choice(list(heroes.keys()))
    enemy_hero = heroes[enemy_name]
    print(f'Вы выбрали: {choice}')
    print(f'Противник: {enemy_name}')
    player_hero.attack()
    if choice == enemy_name:
        print('Ничья!')
    elif choice == 'Warrior' and enemy_name == 'Assassin':
        print('Warrior победил!')
    elif choice == 'Assassin' and enemy_name == 'Mage':
        print('Assassin победил!')
    elif choice == 'Mage' and enemy_name == 'Warrior':
        print('Mage победил!')
    else:
        print(f'{enemy_name} победил!')