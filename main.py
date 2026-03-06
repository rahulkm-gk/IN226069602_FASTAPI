# from fastapi import FastAPI

 

# app = FastAPI()

 

# # ── Temporary data — acting as our database for now ──────────

# products = [

#     {'id': 1, 'name': 'Wireless Mouse', 'price': 499,  'category': 'Electronics', 'in_stock': True },

#     {'id': 2, 'name': 'Notebook',       'price':  99,  'category': 'Stationery',  'in_stock': True },

#     {'id': 3, 'name': 'USB Hub',         'price': 799, 'category': 'Electronics', 'in_stock': False},

#     {'id': 4, 'name': 'Pen Set',          'price':  49, 'category': 'Stationery',  'in_stock': True },

# ]

 

# # ── Endpoint 0 — Home ────────────────────────────────────────

# @app.get('/')

# def home():

#     return {'message': 'Welcome to our E-commerce API'}

 

# # ── Endpoint 1 — Return all products ──────────────────────────

# @app.get('/products')

# def get_all_products():

#     return {'products': products, 'total': len(products)}

 

# # ── Endpoint 2 — Return one product by its ID ──────────────────

# @app.get('/products/{product_id}')

# def get_product(product_id: int):

#     for product in products:

#         if product['id'] == product_id:

#             return {'product': product}

#     return {'error': 'Product not found'}

from fastapi import FastAPI

app = FastAPI()

# Product database
products = [
    {"id": 1, "name": "Mouse", "price": 499, "category": "Electronics", "in_stock": True},
    {"id": 2, "name": "Keyboard", "price": 999, "category": "Electronics", "in_stock": True},
    {"id": 3, "name": "Monitor", "price": 5999, "category": "Electronics", "in_stock": False},
    {"id": 4, "name": "USB Cable", "price": 199, "category": "Accessories", "in_stock": True},

    # Q1 → Add new products
    {"id": 5, "name": "Laptop Stand", "price": 1299, "category": "Accessories", "in_stock": True},
    {"id": 6, "name": "Mechanical Keyboard", "price": 3499, "category": "Electronics", "in_stock": True},
    {"id": 7, "name": "Webcam", "price": 1999, "category": "Electronics", "in_stock": False}
]


# Q1 → Get all products
@app.get("/products")
def get_products():
    return {
        "products": products,
        "total": len(products)
    }


# Q2 → Get product by ID
@app.get("/product/{product_id}")
def get_product(product_id: int):
    for product in products:
        if product["id"] == product_id:
            return product
    return {"message": "Product not found"}


# Q3 → Get products by category
@app.get("/products/category/{category}")
def get_products_by_category(category: str):
    result = []
    for product in products:
        if product["category"].lower() == category.lower():
            result.append(product)

    return {
        "category": category,
        "products": result
    }


# Q4 → Check stock availability
@app.get("/products/in-stock")
def get_in_stock_products():
    stock = []
    for product in products:
        if product["in_stock"] == True:
            stock.append(product)

    return {
        "available_products": stock,
        "total": len(stock)
    }


# Q5 → Bonus: expensive products
@app.get("/products/expensive")
def expensive_products():
    expensive = []

    for product in products:
        if product["price"] > 2000:
            expensive.append(product)

    return {
        "expensive_products": expensive
    }