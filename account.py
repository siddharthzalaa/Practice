from unittest import addModuleCleanup


class Acccount:
    def __init__(self,acc,balance):
        self.acc = acc
        self.balance = balance


    def credit(self,ammount):
        self.balance+= ammount
        previous_balance = self.balance - ammount
        print(f"You had ₹{previous_balance}, added ₹{ammount}, and now your total balance is ₹{self.show_balance()}.")

    def debit(self,acc, ammount):
        self.balance -= ammount
        print(f'₹{ammount} has been deducted from your account and now the total balance is ₹{self.show_balance()}.')

    def show_balance(self):
        return self.balance


acc1 = Acccount(1,8000)

acc1.debit(1,2000)

acc1.credit(3000)


