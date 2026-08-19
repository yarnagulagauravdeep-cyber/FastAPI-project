# pyrefly: ignore [missing-import]  
from fastapi import APIRouter
from src.utils.utils import get_all_products , create_product
from src.dto.productSchema import productschema
productRoutes = APIRouter()

@productRoutes.get("/get-all")
def getAllProducts():
    return get_all_products()

@productRoutes.get("/{id}")
def getOneProduct(id : int):
    all_products = get_all_products()
    for product in all_products:
        if product["id"]==id :
            return product 
    return {"message":"product not found"}

@productRoutes.post("/create")
def createProduct(product : productschema):
    all_products = get_all_products()
    all_products.append(product.model_dump())
    create_product(all_products)
    return {"message":"product sucessfully created"}
    