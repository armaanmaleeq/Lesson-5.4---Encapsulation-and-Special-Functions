class Computer:
    def __init__(self):
        self.__maxPrice = 900
    def sell(self):
        print("\nSelling price:{}".format(self.__maxPrice))
    def setMaxPrize(self, price):
        self.__maxPrice = price

c = Computer()
c.sell()

c.__maxPrice = 1000
c.sell()

c.setMaxPrize(1000)
c.sell()