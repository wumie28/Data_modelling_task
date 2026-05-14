import pydantic
from pydantic import BaseModel


class Department(BaseModel):
    department_name: str
    department_block: str
    lecturer_name: str
    head_of_department: str

user = Department(
    department_name="Chemical Engineering",
    department_block="B",
    lecturer_name="Mr Ajayi",
    head_of_department="Mr Lincoln"
)

print (user)





