from fastapi import FastAPI,HTTPException
from pydantic import BaseModel,Field
app = FastAPI()

products = [
    {"id": 1, "name": "Keyboard", "price": 500000},
    {"id": 2, "name": "Mouse", "price": 300000}
]

class ProductManager(BaseModel):
    id : int = Field(...,gt=0)
    name : str = Field(...,min_length=2)
    price : float = Field(...,gt=0)

@app.post("/products",tags= ["Products"])
async def add_product(new_product:ProductManager):
    products.append(new_product)
    raise HTTPException(
        status_code=201,
        detail='Thêm sản phẩm thành công'
    )

@app.get("/products",tags=["Products"])
async def get_product():
    return {
        "message": "Lấy danh sách thành công",
        "data": products
    }

@app.delete("/products/{delete_id}",tags=["Products"])
async def delete_product(delete_id: int):
    for prd in products:
        if prd["id"] == delete_id:
            products.remove(prd)
            return {"message":"Xóa công việc thành công","data":prd}
        
        raise HTTPException (
            status_code=404,
            detail= "Product not found"
        )