import random

def safe_int(value, default=0):
    """Safely convert a value to an integer, returning a default if conversion fails."""
    try:
        if value in ("Nan",None, '', 'None',"null", "NULL"):
            return default
        return int(value)
    except (ValueError, TypeError):
        return default
    
def maybe(probability:float) -> bool:
    """Return True with the given probability, otherwise False."""
    return random.random() < probability

def introduce_customer_issues(customer: dict, config: dict) -> dict:
    """Introduce data quality issues into a customer record based on the provided configuration."""
 # Duplicate email (no change needed for simulation)
    if maybe(config["missing_email_rate"]):
        customer["email"] = None  # Missing email
    if maybe(config["invalid_email_rate"]):
        customer["email"] = "invalid_email"  # Invalid email
    if maybe(config["missing_city_rate"]):
        customer["city"] = ""  # Missing city
    return customer

def introduce_order_issues(order: dict, config: dict) -> dict:
    """Introduce data quality issues into an order record based on the provided configuration."""
    if maybe(config["duplicate_rate"]):
        order["order_id"] = order["order_id"]  # Duplicate order_id (no change needed for simulation)
    if maybe(config["negative_amount_rate"]):
        order["amount"] = -abs(order["amount"])  # Negative amount
    if maybe(config["invalid_amount_rate"]):
        order["amount"] = "invalid_amount"  # Invalid amount
    if maybe(config["missing_product_rate"]):
        order["product_id"] = None  # Missing product_id
    if maybe(config["invalid_status_rate"]):
        order["status"] = "invalid_status"  # Invalid status
    return order

def introduce_product_issues(product: dict, config: dict) -> dict:
    """Introduce data quality issues into a product record based on the provided configuration."""
    if maybe(config["duplicate_rate"]):
        product["product_id"] = product["product_id"]  # Duplicate product_id (no change needed for simulation)
    if maybe(config["missing_name_rate"]):
        product["name"] = None  # Missing name
    if maybe(config["category_mismatch_rate"]):
        product["category"] = "Invalid Category"  # Invalid category
    if maybe(config["zero_price_rate"]):
        product["price"] = 0.0  # Zero price
    if maybe(config["invalid_price_rate"]):
        product["price"] = "invalid_price"  # Invalid price
    if maybe(config["schema_drift_rate"]):
        product["extra_field"] = "unexpected_value"  # Schema drift (extra field)
    return product