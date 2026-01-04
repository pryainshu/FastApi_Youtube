import json
from pathlib import Path
from typing import List, Dict

data_file =Path(__file__).parent.parent /"data" /"dummy.json"

def load_products()->List[Dict]:
    if not data_file.exists():
        return []
    with open(data_file, 'r', encoding="utf-8")as file:
        return json.load(file)
    
def get_all_products()->List[Dict]:
    return load_products()

def save_products(products :List[Dict])->None:
    with open (data_file, "w", encoding='utf-8')as f:
        json.dump(products, f , indent =2, ensure_ascii =False)

def add_product(product: Dict)-> Dict:
    products =get_all_products()

    if any(p['sku'] ==product["sku"]for p in product):
        raise ValueError ("SKU already Exists")
    products.append(product)
    save_products(products)
    return product