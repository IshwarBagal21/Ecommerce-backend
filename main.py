from fastapi import FastAPI

app = FastAPI()

products = []

@app.get("/")
def home():
    return {"message": "Backend is running"}

@app.get("/products")
def get_products():
    return products

@app.post("/products")
def add_product(product: dict):
    products.append(product)
    return {"message": "Product added"}

@app.get("/products/{product_id}")
def get_product(product_id: int):
    if product_id < len(products):
        return products[product_id]
    return {"error": "Not found"}