
import pydantic
from pydantic import BaseModel



class Product(BaseModel):
    name: str
    price: float
    quantity: int
    in_stock: bool


product = Product(
    name="Laptop",
    price=1200.50,
    quantity=5,
    in_stock=True
)

print(product)







