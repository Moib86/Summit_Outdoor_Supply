import pandas as pd

EXPECTED_SCHEMA = {
    "customers": {
        "customer_id": "int64",
        "first_name": "string",
        "last_name": "string",
        "email": "string",
        "city": "string",
        "state": "string",
        "signup_date": "date"
    },
    "order_items": {
        "order_item_id": "int64",
        "order_id": "int64",
        "product_id": "int64",
        "quantity": "int64",
        "unit_price": "float64",
        "discount_amount": "float64"
    },
    "orders": {
        "order_id": "int64",
        "customer_id": "int64",
        "order_date": "datetime64[ns]",
        "order_status": "string",
        "sales_channel": "string"
    },
    "products": {
        "product_id": "int64",
        "product_name": "string",
        "category": "string",
        "unit_cost": "float64",
        "list_price": "float64",
        "active": "bool"
    },
    "payments": {
        "payment_id": "int64",
        "order_id": "int64",
        "payment_date": "datetime64[ns]",
        "payment_method": "string",
        "payment_amount": "float64",
        "payment_status": "string"
    },
    "returns": {
        "return_id": "int64",
        "order_item_id": "int64",
        "return_date": "date",
        "return_quantity": "int64",
        "reason_reason": "string"
    }
}