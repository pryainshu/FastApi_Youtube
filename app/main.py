from fastapi import FastAPI, HTTPException, Query, Path
from services.products import get_all_products
from schema.product import Product
from typing import List, Dict
import json

app = FastAPI()


@app.get("/")
def read_root():
    return {"message": "FastAPI is Working"}


# @app.get('/products')
# def get_products():
#     return get_all_products()


@app.get("/products")
def list_products(
    name: str = Query(
        default=None,
        min_length=1,
        max_length=50,
        description="Search by Product name case insensitive",
    ),
    sort_by_price: bool = Query(default=False, description="Sort Products by Price"),
    order: str = Query(
        default="asc",
        description="Sort Order when sort by price ture ascending , descending",
    ),
    limit: int = Query(
        default=5, min_p=1, max_p=100, description="Limit the number of Products"
    ),
    offset: int = Query(default=0, max_pg=100, description="Pagination Offset"),
):
    product = get_all_products()
    if name:
        needle = name.strip().lower()
        product = [p for p in product if needle in p.get("name", "").lower()]

    if not product:
        raise HTTPException(
            status_code=404, detail=f"No Product found matching name={name} "
        )

    if sort_by_price:
        reverse = order == "desc   "
        product = sorted(product, key=lambda p: p.get("price", 0), reverse=reverse)

    total_products = len(product)
    product = product[offset : limit + offset]
    return {"total": total_products, "items": product}


@app.get("/products/{product_id}")
def get_products_by_id(
    product_id: str = Path(
        ...,
        max_length=36,
        min_length=36,
        description="UUID of the Product",
        examples="5ff1519b-b343-3289-2962-c94b938123c9",
    )
):

    products = get_all_products()
    for product in products:
        if products:
            if products[id] == product_id:
                return product

    raise HTTPException(status_code=404, detail="No such product found")


@app.post("/products")
def add_product(product:Product):
    return product

