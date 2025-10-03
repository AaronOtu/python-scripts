# word = input("Please enter a word: ")
# word = word[::-1]
# print(word)

class Account:
    def __init__(self,balance):
        self.balance = balance
        
    def deposit(self,amount):
        if amount < 0:
            raise ValueError('Amount can\'t be a negative number')
        initial = self.balance
        balance = self.balance + amount
        self.balance = balance
        print(f"initial balance {initial}")
        print(f"you have deposited {balance}")
        
    def withdraw(self,amount):
        if amount > self.balance: 
             raise ValueError(f"Your balance is {self.balance} you can't withdraw {amount}")
        else:
           initial = self.balance
           balance = self.balance - amount 
           self.balance = balance
           print(f"you have withdraw {amount}")
           print(f"initial balance {initial} current balance is {self.balance}") 
            
            
            
            
accounts = Account(0)   
accounts.deposit(200)
accounts.withdraw(100)
accounts.withdraw(40)
accounts.withdraw(60)


   