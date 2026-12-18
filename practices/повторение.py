class Pet:
    def __init__(self, name, energy, power):
        self.name = name
        self.energy = energy
        self.power = power
    def info(self):
        print(f'pet name: {self.name}, pet energy: {self.energy}, pet power: {self.power}')
    def attack(self):
        self.energy -= 10
        if self.energy <= 9:
            print(f"you don't have enough energy to attack, your energy:{self.energy}")
        print(f'{self.name} is attacking minus 10 energy, energy:{self.energy}')
    def sleep(self):
        self.energy += 15
        print(f'{self.name} get rest plus 15 energy, energy:{self.energy}')

