from pydantic import BaseModel

#instead of writing all the variables in the parameter brackets separately hamne yaha
#base models bana diye. way more efficient.
#also now if python gets any other input it'll reject that
class Register(BaseModel):
    name : str
    number : int

class Login(BaseModel):
    number : int

class Cart(BaseModel): 
    customer_id : int
    item_id : int
    quantity : int

class Checkout(BaseModel):
    customer_id : int
    address : str
