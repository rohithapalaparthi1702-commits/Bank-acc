

class bank:

 
    def init__(self):
        self.bal = 0
        print("Welcom to the SBI")

    def deposite(self):
        amount = float(input("Enter amount to be Deposited: "))
        self.bal += amount
        print("\n deposited amount :",amount)

    def withdraw(self):
        amount = float(input("Enter amount to be withdrawn: "))
        if self.bal >= amount:
           self.bal -= amount
           print("\nYou Withdraw:",amount)
        else:
            print("Insufficient balance")
    def display(self):
        print("\nNet availble Balance =",self.bal)


s = bank()
s.deposite()
s.withdraw()
s.display()
