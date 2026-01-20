class BankAccount:
    def __init__(self, owner, balance):
        self.owner = owner
        self.balance = balance
        self.daily_limit = 1000

    def withdraw(self, amount):
        if amount > self.daily_limit:
            print("Kunlik limitdan oshib ketdi")
        elif amount > self.balance:
            print("Balans yetarli emas")
        else:
            self.balance -= amount
            print("Pul yechildi")

account = BankAccount("Ali", 3000)
account.withdraw(800)
print("Balans:", account.balance)

















