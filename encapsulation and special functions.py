class bankAccount:
    def __init__(self, balance):
        self.__balance=balance

    def __check_balance(self):
        print(self.__balance)

    def deposit(self, amount):
        if amount>0:
            self.__balance+=amount

    def withdraw(self, amount):
        if amount<=self.__balance:
            self.__balance-=amount

    def get_balance(self):
        return self.__balance
    
acc=bankAccount(80000)
acc.deposit(7000)
acc.withdraw(4000)
print(acc.get_balance())
#print(acc.__balance) #error bcuz privated

#setter function

class computer:

    def __init__(self):
         self.__maxprice=900

    def sell(self):
        print("selling price:{}".format(self.__maxprice))

    def setMaxPrice(self, price): #setter
        self.__maxprice=price

c=computer()
c.sell()

#trying to change price
c.__maxprice=1200
c.sell()

#using the setter function
c.setMaxPrice(1100)
c.sell()

#str method

class point:
    def __init__(self, x=0,y=0):
        self.x=x
        self.y=y

    #method to print points to coordinate format
    def __str__(self):
        return "({0},{1})".format(self.x, self.y)
    
p1=point(2,3)
print(p1)