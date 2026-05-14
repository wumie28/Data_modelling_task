import pydantic
from pydantic import BaseModel,field_serializer,ValidationError,Field



class Student (BaseModel) :
  name : str = Field (min_length =3)
  age :  int = Field (age= 16,legth =60)
  email : str




