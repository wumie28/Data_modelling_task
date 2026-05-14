import pydantic
from pydantic import BaseModel


class Product(BaseModel):
    name:str
    price :float
    quantity:int
    in_stock :bool


user = Product(
    name = "Swiss_Bag",
    price = 150000.00,
    quantity = 3,
    in_stock = True

)

print(user)