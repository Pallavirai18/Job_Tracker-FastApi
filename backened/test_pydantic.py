#from pydantic import validate_call

#@validate_call
#def calculate_total(price:int,quantity:int):
   # total=price*quantity
    #return total
#print(calculate_total("200",12))


from pydantic import BaseModel

class product(BaseModel):
    product_name:str
    price:int
    in_stock: bool=True

product=product(product_name="keyboard",price=1500)
print(product.model_dump_json())