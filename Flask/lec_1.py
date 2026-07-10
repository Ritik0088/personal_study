from fastapi import FastAPI, Request
from mockdata import products

app = FastAPI()

@app.get("/")
def first():
    return "hello"

@app.get("/products")
def get_products():
    return products

# @app.get("/products/{product_id}")
# def get_products(product_id:int ):
#     return {
#         "id":product_id
#     }


## Path Params
@app.get("/products/{product_id}")
def get_product(product_id:int):
    for oneProduct in products:
        if oneProduct.get("id") == product_id:
            return oneProduct
        
    return {
        "error": "Product not found"
    }

# queery params


@app.get("/greet")
def greet_user(name:str, age:int):
    return f"hello {name} your age is {age}"

# @app.get("/greet")
# def greet_user(request: Request): 
#     query_params=dict(request.query_params)
#     print(query_params)
#     return {
#         "greet": f"Hello {query_params.get("name")},Your age is {query_params.get("age")}"
#     }

