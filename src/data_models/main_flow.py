from .entities import Order
from .schemas import OrderIn, OrderOut

raw_data = {"items": ["Laptop", "Mouse"], "total": 1000.0}

order_in = OrderIn(**raw_data)

order_entity = Order(id=1, items=order_in.items, total=order_in.total)

result = OrderOut(
    id=order_entity.id, 
    total_with_tax=order_entity.get_total_with_tax()
)

print(f"Resultado validado: {result}")