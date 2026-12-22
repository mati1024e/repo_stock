from src.stock import Stock
from src.portafolio import Portafolio

meta = Stock('Meta',100)
karina_aespa = Stock('yoo-jimin',10000)
jinbe = Stock('jinbe',500)

portafolio = Portafolio()

portafolio.add_stock(meta,quantity=2)
portafolio.add_stock(karina_aespa,quantity=60)

portafolio.set_percentage(meta, 40)
portafolio.set_percentage(karina_aespa, 60)

# print(meta.name)
# print(meta.price)


print(portafolio.total_value())
results = portafolio.rebalance()

for result in results:
    print(result["stock"], result["operacion"], result["Cantidad"])
