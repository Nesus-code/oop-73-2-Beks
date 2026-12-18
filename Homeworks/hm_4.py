rates = {
   "KGS": 1,
   "USD": 89,
   "EUR": 96,
   "RUB": 1.2
}
class Money:
    def __init__(self, amount, currency):
        self.amount = amount
        self.currency = currency
    def convert(self):
        return self.amount * rates[self.currency]
    def __add__(self, other):
        result = self.convert() + other.convert()
        return Money(result, 'kgs')
    def __sub__(self, other):
        result = self.convert() - other.convert()
        return Money(result, 'kgs')
    def __mul__(self, nomber):
        result = self.convert() * nomber
        retutn = Money(result, self.currency)
    def __truediv__(self, nomber):
        result = self.convert() / nomber
        retutn = Money(result, self.currency)
    def __str__(self):
        return f'{self.amount} {self.currency}'
money1 = Money(100, 'USD')
money2 = Money(5000, 'KGS')
result = money1 + money2
print(result)
