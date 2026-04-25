
"  You can create your own exception class for you application's specific error"

#custom exception class
class InsufficientFundsError(Exception):    # Inherting Exception clss
    def __init__(self, balance, amount):
        self.balance = balance
        self.amount = amount
        super().__init__(f"Cannot withdraw ₹{amount}. Available balance: ₹{balance}")


class InvalidAccountNumber(Exception):
    pass


class BankAccount:
    def __init__(self, owner, balance):
        self.__balance = balance
        self.owner = owner
    
    def withdraw(self, amount):
        if amount<0:
            raise ValueError("Withdrawal amount must be positive")
        if amount > self.balance:
            raise InsufficientFundsError(self.__balance, amount)
        self.__balance -= amount
        print(f"₹{amount} withdrawn. Balance: ₹{self.__balance}")

    @property
    def balance(self):
        return self.__balance
    

bank = BankAccount("Haresh", 20000)

bank.withdraw(1000)

try:
    bank.withdraw(-120)
except ValueError:
    print("Change the amount")

bank.withdraw(30000)