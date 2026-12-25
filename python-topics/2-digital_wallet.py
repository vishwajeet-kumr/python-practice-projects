class Wallet:
    def __init__(self, owner_name: str, wallet_id: int, balance: int = 0) -> None:
        if balance < 0:
            raise ValueError("Balance Can't be Negative")
        self.owner_name = owner_name
        self.wallet_id = wallet_id
        self._balance = balance

    @property
    def balance(self):
        return self._balance
    
    @property
    def deposit(self):
        return self._balance

    @deposit.setter
    def deposit(self, amount):
        if amount > 0:
            self._balance += amount
            print(f"Amount Deposited: {amount}\n"
                  f"Total Balance: {self._balance}")
        else:
            print(f"Invalid Amount: {amount}")
    
    @property
    def withdraw(self):
        return self._balance

    @withdraw.setter
    def withdraw(self, amount):
        if 0 < amount <= self._balance:
                self._balance -= amount
                print(f"Amount Withdrawn: {amount}\n"
                    f"Total Balance: {self._balance}")
        else:
            print(f"Invalid Amount: {amount}")


    def display_details(self) -> str:
        return (
            f"Account Holder Name: {self.owner_name}\n"
            f"Wallet Id: {self.wallet_id}\n"
            f"Current Balance: {self._balance}"
        )


wallet1 = Wallet("Vishwajeet", 1001, 5000)
print(wallet1.display_details())
wallet1.deposit = -1500
wallet1.withdraw = 500
print(wallet1.balance)

wallet2 = Wallet("Sujeet", 1002, 2000)
print(wallet2.display_details())
wallet2.deposit = 1000
wallet1.withdraw = 500
print(wallet2.balance)

