# pyrefly: ignore [missing-import]
from pydantic import BaseModel

class productschema(BaseModel):
    id : int 
    name : str
    cateogary : str
    price : int = 0
    stock : int = 0
    rating : float = 0


