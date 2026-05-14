import pydantic
from pydantic import BaseModel
from typing import Optional



class User(BaseModel):
    name: str
    email: str
    age: Optional[int] = None
    active: bool = True


user1 = User(
    name="Ada",
    email="onmydare@gmail.com",
    age=20
)

user2 = User(
    name="Ada",
    email="onmydare@gmail.com"
)


print(user1)
print(user2)