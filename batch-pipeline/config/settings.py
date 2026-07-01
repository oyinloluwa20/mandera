import os
from datetime import timezone, datetime

MONGO_URI = os.getenv("MONGO_URI", "")
MONGO_DB = os.getenv("MONGO_DB", "mandera_analytics")

MONGO_COLLECTIONS = {
    "customers": "customers",
    "orders": "orders",
    "products": "products",
}


ORDER_MIN = 2000
ORDER_MAX = 5000
CUSTOMER_MIN = 10
CUSTOMER_MAX = 20
PRODUCT_MIN = 5
PRODUCT_MAX = 10

REGIONS =["Mandera East", "Mandera west", "Mandera central"]
PAYMENT_STATUS = ["Pending", "Completed", "Failed"]

PRODUCT_CATEGORIES = {
    "Electronics":["Wireless Earbuds", "Smartphone", "Laptop", "Smartwatch", "Bluetooth Speaker"],
    "Home Appliances": ["Air Conditioner", "Refrigerator", "Washing Machine", "Microwave Oven", "Vacuum Cleaner"],
    "Fashion": ["T-shirt", "Jeans", "Sneakers", "Jacket", "Sunglasses"],
    "Books": ["Fiction Novel", "Science Textbook", "Biography", "Children's Book", "Cookbook"],
   
}



POSTGRES_CONFIG = {
    "host": os.getenv("POSTGRES_HOST", "localhost"),
    "port": int(os.getenv("POSTGRES_PORT", 5432)),
    "database": os.getenv("POSTGRES_DB", "mandera_warehouse"),
    "user": os.getenv("POSTGRES_USER", "pipeline"),
    "password": os.getenv("POSTGRES_PASSWORD", "pipeline_secret"),
}


POSTGRES_URL = f"postgresql://{POSTGRES_CONFIG['user']}:{POSTGRES_CONFIG['password']}@{POSTGRES_CONFIG['host']}:{POSTGRES_CONFIG['port']}/{POSTGRES_CONFIG['database']}"

RAW_TABLES = {
    "customers": "raw.customers_raw",
    "orders": "raw.orders_raw",
    "products": "raw.products_raw",
}


STAGING_TABLES = {
    "customers": "staging.customers_clean",
    "orders": "staging.orders_clean",
    "products": "staging.products_clean",}

MINIO_ENDPOINT = os.getenv("MINIO_ENDPOINT", "http://localhost:9000")
MINIO_ACCESS_KEY = os.getenv("MINIO_ROOT_USER", "minioadmin")
MINIO_SECRET_KEY = os.getenv("MINIO_ROOT_PASSWORD", "minioadmin123")
MINIO_BUCKET = os.getenv("MINIO_BUCKET", "mandera-raw")


def today_partition() -> str:
    """Returns the current date in YYYY-MM-DD format for partitioning."""
    return datetime.now(timezone.utc).strftime("%Y/%m/%d/")


NUMBER_OF_BATCHES = int(os.getenv("NUMBER_OF_BATCHES", 2))

BATCH_SCHEDULE_HOURS =[7,15]


def generate_batch_id() -> str:
    """Generates a unique batch ID based on the current timestamp."""
    return datetime.now(timezone.utc).strftime("%Y%m%d%H%M%S")