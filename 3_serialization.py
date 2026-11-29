from pydantic import BaseModel
from typing import List

class address (BaseModel):
    city:str
    country:str
    pin_code :int
    
class patient (BaseModel):
    name:str
    age :int 
    address : address

address_de={'city':'Lahore','country':'pakistan','pin_code':54034}
address1 = address(**address_de)
patient_de={'name':'Ahmad','age':23,'address':address1}
patient1 = patient(**patient_de)
temp = patient1.model_dump(include=['name'])
print(temp)
print(type(temp))

