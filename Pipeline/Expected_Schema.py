import pandas as pd

EXPECTED_SCHEMA = {
    "customers.csv": {
        "customer_id": "int64",
        "first_name": "string",
        "last_name": "string",
        "email": "string",
        "city": "string",
        "state": "string",
        "signup_date": "datetime64[ns]"
    },
    "order_items.csv": {
        "order_item_id": "int64",
        "order_id": "int64",
        "product_id": "int64",
        "quantity": "int64",
        "unit_price": "float64",
        "discount_amount": "float64"
    },
    "orders.csv": {
        "order_id": "int64",
        "customer_id": "int64",
        "order_date": "datetime64[ns]",
        "order_status": "string",
        "sales_channel": "string"
    },
    "products.csv": {
        "product_id": "int64",
        "product_name": "string",
        "category": "string",
        "unit_cost": "float64",
        "list_price": "float64",
        "active_flag": "string"
    },
    "payments.csv": {
        "payment_id": "int64",
        "order_id": "int64",
        "payment_date": "datetime64[ns]",
        "payment_method": "string",
        "payment_amount": "float64",
        "payment_status": "string"
    },
    "returns.csv": {
        "return_id": "int64",
        "order_item_id": "int64",
        "return_date": "datetime64[ns]",
        "return_quantity": "int64",
        "return_reason": "string"
    }
}