class Portafolio:

    def __init__(self):
        self.stock={}
        self.cartera={}

    def add_stock(self,stock, quantity):
        '''Agrega una accion y la cantidad dentro del portafolio en un diccionario '''
        if quantity < 0:
            raise ValueError("La cantidad no puede ser negativa")
        self.stock[stock]=quantity

    def set_percentage(self,stock,percentage):
       '''Define el porcentaje  de la accion '''
       if percentage < 0 or percentage > 100:
            raise ValueError("Ingrese un porcentaje válido")
       self.cartera[stock] = percentage / 100

    def total_value(self):
        '''Calcula el total del portafolio sumando los resultados '''
        total = 0
        for stock, quantity in self.stock.items():
            # print(stock.name,quantity)
            total+=stock.current_price() * quantity
        return total
    
    def rebalance(self):
        '''Un dolor de cabeza calcula la diferencia y determina la cantidad de acciones que se deben comprar '''
        operations = []
        if round(sum(self.cartera.values()), 3) != 1:
            raise ValueError("Los porcentajes deben sumar 100%")
        total = self.total_value()
        all_stocks = set(self.stock) | set(self.cartera)
        for stock in all_stocks:
            percentage = self.cartera.get(stock, 0)
            total_for=percentage*total
            quantity = self.stock.get(stock, 0)
            # print(stock.name,total_for,quantity)
            current_value = quantity * stock.current_price()
            dif = total_for-current_value
            # print(dif)
            
            trade = dif / stock.current_price()

            if dif > 0:
                operations.append({
                    "stock": stock.name,
                    "operacion": "Comprar",
                    "Cantidad": trade
                })
                
            elif dif < 0:
                operations.append({
                    "stock": stock.name,
                    "operacion": "Vender",
                    "Cantidad": trade
                })
            
            else: 
                operations.append({
                    "stock": stock.name,
                    "operacion": "Mantener",
                    "Cantidad": 0
                })
        return operations
            
        