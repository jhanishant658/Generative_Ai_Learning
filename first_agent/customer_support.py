from langchain.tools import tool    
from product import products
@tool
def get_product_info(product_name: str):
    """Get information about a specific product."""
    for product in products:
        if product["name"] == product_name:
            return product
    return {"error": "Product not found"}
@tool
def list_all_products():
    """List all available products."""
    return products
@tool
def compare_product_prices(product_name1: str, product_name2: str):
    """Compare prices of two products."""
    product1 = next((p for p in products if p["name"] == product_name1), None)
    product2 = next((p for p in products if p["name"] == product_name2), None)
    
    if not product1 or not product2:
        return {"error": "One or both products not found"}
    
    price_comparison = {
        "product1": {"name": product1["name"], "price": product1["price"]},
        "product2": {"name": product2["name"], "price": product2["price"]},
        "cheaper_product": product1["name"] if product1["price"] < product2["price"] else product2["name"]
    }
    
    return price_comparison
def get_product_description(product_name: str):
    """Get the description of a specific product."""
    for product in products:
        if product["name"] == product_name:
            return product["description"]
    return {"error": "Product not found"}