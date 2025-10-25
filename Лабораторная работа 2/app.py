from fastapi import FastAPI, HTTPException
from models import Product

app = FastAPI()

products = [
    Product(product_id=1, name='Компьютер', category='Компьютеры и ПО', price=70_000),
    Product(product_id=2, name='Ноутбук', category='Ноутбуки и аксессуары', price=45_000),
    Product(product_id=3, name='Смартфон', category='Смартфоны и гаджеты', price=60_000)
]


@app.get('/product/{product_id}')
def get_product_info(product_id: int):
    for product in products:
        if product.product_id == product_id:
            return product
    raise HTTPException(status_code=404, detail='Товар не найден.')


@app.get('/products/search')
def filter_products_by(keyword: str, category: str | None = None, limit: int = 10):
    result = []
    for p in products:
        if keyword.lower() in p.name.lower() and (category is None or category == p.category):
            result.append(p)
    return result[:limit]
