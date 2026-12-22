class Stock:

    def __init__(self,action,price):
        self.action = action
        self.price = price

    def curren_price(self):
        return self.price
    
    def update_price(self,newPrice):
        self.price = newPrice
        return self.price