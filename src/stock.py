class Stock:

    def __init__(self,name,price):
        self.name = name
        self.price = price

    
    def current_price(self):
        '''Devuelve Precio actual de la accion'''
        return self.price
    
    def update_price(self,newPrice):
        '''Actualiza el precio de la accion validando que mas que )'''
        if newPrice <=0 :
           raise ValueError("Ingrese un valor valido")
        self.price = newPrice
        return self.price