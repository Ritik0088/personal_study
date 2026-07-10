from fastapi import FastAPI, Request
from mockdata import products
from dtos import ProductDTO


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

   

# different types of HTTP Methods
#Post
@app.post("/create-product")
def create_product(product_data: ProductDTO):
    product_data=product_data.model_dump()
    # print(product_data)
    products.append(product_data)
    return {"status ":"Product created successfully...","data":products}



#Put

@app.put("/update-product/{product_id}")
def update_product(product_id:int, product_data: ProductDTO):
    for index, oneProduct in enumerate(products):
        if oneProduct.get("id") == product_id:
            products[index]=product_data.model_dump()
            return {"status ":"Product updated successfully...","product":product_data}
        return{
            "error"
        }




@app.delete("/delete-product/{product_id}")
def delete_product(product_id:int):
    for index, oneProduct in enumerate(products):
        if oneProduct.get("id") == product_id:
            deleted_product=products.pop(index)
            return {"status ":"Product deleted successfully...","deleted_product":deleted_product}
    return {"error": "Product not found"}

## how to validate data - DTOS
## How to call diffferent HTTP Methods
