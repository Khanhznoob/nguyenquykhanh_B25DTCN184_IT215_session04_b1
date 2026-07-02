from fastapi import FastAPI

app = FastAPI()

products = [
    {"id": 1, "name": "Laptop Dell", "price": 15000000},
    {"id": 2, "name": "Chuột Logitech", "price": 350000},
    {"id": 3, "name": "Bàn phím cơ", "price": 1200000}
]

@app.get("/products/{product_id}")
def get_product_detail(product_id: int):
    for product in products:
        if product["id"] == product_id:
            return product

    return {
        "message": "Không tìm thấy sản phẩm"
    }
# sua @app.get("/products/product_id") -> @app.get("/products/{product_id}")
# test case
# GET /products/1
# {"id": 1, "name": "Laptop Dell", "price": 15000000}
# GET /products/2
# {"id": 2, "name": "Chuột Logitech", "price": 350000}
# GET /products/10
# {"message": "Không tìm thấy sản phẩm"}
# GET /products/abc
# {
#   "detail": [
#     {
#       "type": "int_parsing",
#       "loc": ["path", "product_id"],
#       "msg": "Input should be a valid integer, unable to parse string as an integer"
#     }
#   ]
# }