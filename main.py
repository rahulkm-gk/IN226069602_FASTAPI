<<<<<<< HEAD
from fastapi import FastAPI, Query
from pydantic import BaseModel, Field
from typing import Optional, List

app = FastAPI()

# -------------------------------
# Temporary Database
# -------------------------------
products = [
    {'id': 1, 'name': 'Wireless Mouse', 'price': 499, 'category': 'Electronics', 'in_stock': True},
    {'id': 2, 'name': 'Notebook', 'price': 99, 'category': 'Stationery', 'in_stock': True},
    {'id': 3, 'name': 'USB Hub', 'price': 799, 'category': 'Electronics', 'in_stock': False},
    {'id': 4, 'name': 'Pen Set', 'price': 49, 'category': 'Stationery', 'in_stock': True},
]

feedback = []

# -------------------------------
# Home API
# -------------------------------
@app.get("/")
def home():
    return {"message": "Welcome to our E-commerce API"}

# -------------------------------
# Get All Products
# -------------------------------
@app.get("/products")
def get_products():
    return {"products": products}

# -------------------------------
# Q1 Filter Products
# -------------------------------
@app.get("/products/filter")
def filter_products(
    category: str = Query(None),
    max_price: int = Query(None),
    min_price: int = Query(None),
    in_stock: bool = Query(None)
):

    result = products

    if category:
        result = [p for p in result if p["category"] == category]

    if max_price:
        result = [p for p in result if p["price"] <= max_price]

    if min_price:
        result = [p for p in result if p["price"] >= min_price]

    if in_stock is not None:
        result = [p for p in result if p["in_stock"] == in_stock]

    return {"filtered_products": result}

# -------------------------------
# Q2 Product Price
# -------------------------------
@app.get("/products/{product_id}/price")
def product_price(product_id: int):

    for product in products:
        if product["id"] == product_id:
            return {
                "name": product["name"],
                "price": product["price"]
            }

    return {"error": "Product not found"}

# -------------------------------
# Q3 Customer Feedback
# -------------------------------
class CustomerFeedback(BaseModel):
    customer_name: str = Field(..., min_length=2)
    product_id: int = Field(..., gt=0)
    rating: int = Field(..., ge=1, le=5)
    comment: Optional[str] = None


@app.post("/feedback")
def submit_feedback(data: CustomerFeedback):

    feedback.append(data.dict())

    return {
        "message": "Feedback submitted successfully",
        "feedback": data,
        "total_feedback": len(feedback)
    }

# -------------------------------
# Q4 Product Summary
# -------------------------------
@app.get("/products/summary")
def summary():

    in_stock = [p for p in products if p["in_stock"]]
    out_stock = [p for p in products if not p["in_stock"]]

    expensive = max(products, key=lambda x: x["price"])
    cheapest = min(products, key=lambda x: x["price"])

    categories = list(set(p["category"] for p in products))

    return {
        "total_products": len(products),
        "in_stock": len(in_stock),
        "out_of_stock": len(out_stock),
        "most_expensive": expensive,
        "cheapest": cheapest,
        "categories": categories
    }

# -------------------------------
# Q5 Bulk Order
# -------------------------------
class OrderItem(BaseModel):
    product_id: int = Field(..., gt=0)
    quantity: int = Field(..., gt=0, le=50)


class BulkOrder(BaseModel):
    company_name: str
    contact_email: str
    items: List[OrderItem]


@app.post("/orders/bulk")
def bulk_order(order: BulkOrder):

    confirmed = []
    failed = []
    total = 0

    for item in order.items:

        product = next((p for p in products if p["id"] == item.product_id), None)

        if not product:
            failed.append({"product_id": item.product_id, "reason": "Product not found"})

        elif not product["in_stock"]:
            failed.append({"product_id": item.product_id, "reason": "Out of stock"})

        else:
            subtotal = product["price"] * item.quantity
            total += subtotal

            confirmed.append({
                "product": product["name"],
                "quantity": item.quantity,
                "subtotal": subtotal
            })

    return {
        "company": order.company_name,
        "confirmed_orders": confirmed,
        "failed_orders": failed,
        "grand_total": total
=======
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
>>>>>>> d96f95b3d10dc87f5ffe8b4ff4d44300a46382c5
    }