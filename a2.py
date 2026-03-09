class computer:
    def __init__(self):
        self.__Maxprice=90000
    def display(self):
        print("The maximum price is:",self.__Maxprice)
    def setMaxprice(self,price):
        self.__Maxprice=price

comp=computer()
comp.display()
comp.__Maxprice=50000
comp.display()
comp.setMaxprice(110000)
comp.display()