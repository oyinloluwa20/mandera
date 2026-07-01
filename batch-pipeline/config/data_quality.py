DATA_QUALITY_PROFILE = {
    "customer": {
        "duplicate_rate": 0.4,  # 10% of customers will have duplicate emails
        "missing_email_rate": 0.4,
        "invalid_email_rate": 0.4,  # 10% of customers will have invalid emails
        "missing_city_rate": 0.4,  # 10% of customers will have missing phone numbers
    },

    "order": {
        "duplicate_rate": 0.4,  # 10% of orders will have duplicate order_ids
        "negative_amount_rate": 0.4,  # 10% of orders will have missing customer_ids
        "invalid_amount_rate": 0.4,  # 10% of orders will have invalid customer_ids
        "missing_product_rate": 0.4,  # 10% of orders will have missing product_ids
        "invalid_status_rate": 0.4,  # 10% of orders will have invalid product_ids
    },

    "product": {
        "duplicate_rate": 0.3,  # 10% of products will have duplicate product_ids
        "missing_name_rate": 0.42,  # 10% of products will have missing names
        "category_mismatch_rate": 0.4,  # 10% of products will have invalid categories
        "zero_price_rate": 0.4,  # 10% of products will have negative prices
        "invalid_price_rate": 0.4,
        "schema_drift_rate": 0.4,  # 10% of products will have invalid prices

    },
}