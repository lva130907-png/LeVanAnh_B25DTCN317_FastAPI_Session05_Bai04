""" 
Input: product_id , code, name, price, stock 

Output thành công -> Cập nhật thành công và trả về thông tin sản phẩm.

Output thất bại
    Product not found
    Product code already exists
    Dữ liệu không hợp lệ (tên rỗng, giá ≤ 0, tồn kho < 0)

Giải pháp 1
    Duyệt danh sách products
    Tìm sản phẩm theo product_id
    Kiểm tra code có bị trùng không
    Cập nhật thông tin sản phẩm

Giải pháp 2
    Chuyển products thành dict với id làm khóa
    Tìm sản phẩm bằng product_id
    Kiểm tra code trùng
    Cập nhật dữ liệu
 """

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

app = FastAPI()

products = [
    {"id": 1, "code": "SP001", "name": "Keyboard", "price": 500000, "stock": 10},
    {"id": 2, "code": "SP002", "name": "Mouse", "price": 300000, "stock": 5}
]

class ProductUpdate(BaseModel):
    code: str
    name: str = Field(..., min_length=1)
    price: float = Field(gt=0)
    stock: int = Field(ge=0)

@app.put("/products/{product_id}")
def update_product(product_id: int, product: ProductUpdate):

    update_product = None

    for p in products:
        if p["id"] == product_id:
            update_product = p
            break

    if update_product is None:
        raise HTTPException(
            status_code=404,
            detail="Product not found"
        )

    for p in products:
        if p["code"] == product.code and p["id"] != product_id:
            raise HTTPException(
                status_code=400,
                detail="Product code already exists"
            )

    update_product["code"] = product.code
    update_product["name"] = product.name
    update_product["price"] = product.price
    update_product["stock"] = product.stock

    return {
        "message": "Update product successfully",
        "data": update_product
    }