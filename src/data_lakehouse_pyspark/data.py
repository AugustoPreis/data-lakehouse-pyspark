from datetime import date


def build_customers_rows() -> list[dict[str, object]]:
    return [
        {
            "customer_id": 1,
            "full_name": "Ana Souza",
            "email": "ana.souza@example.com",
            "city": "São Paulo",
            "created_at": date(2026, 1, 5),
        },
        {
            "customer_id": 2,
            "full_name": "Bruno Lima",
            "email": "bruno.lima@example.com",
            "city": "Campinas",
            "created_at": date(2026, 1, 8),
        },
        {
            "customer_id": 3,
            "full_name": "Carla Mendes",
            "email": "carla.mendes@example.com",
            "city": "Belo Horizonte",
            "created_at": date(2026, 1, 11),
        },
        {
            "customer_id": 4,
            "full_name": "Diego Rocha",
            "email": "diego.rocha@example.com",
            "city": "Curitiba",
            "created_at": date(2026, 1, 18),
        },
    ]


def build_products_rows() -> list[dict[str, object]]:
    return [
        {
            "product_id": 1,
            "product_name": "Notebook 14",
            "category": "Tecnologia",
            "unit_price": 3200.0,
        },
        {
            "product_id": 2,
            "product_name": "Mouse Sem Fio",
            "category": "Tecnologia",
            "unit_price": 120.0,
        },
        {
            "product_id": 3,
            "product_name": "Cadeira Ergonômica",
            "category": "Escritório",
            "unit_price": 980.0,
        },
        {
            "product_id": 4,
            "product_name": "Monitor 27",
            "category": "Tecnologia",
            "unit_price": 1450.0,
        },
    ]


def build_orders_rows() -> list[dict[str, object]]:
    return [
        {
            "order_id": 1,
            "customer_id": 1,
            "order_date": date(2026, 2, 2),
            "status": "NEW",
            "total_amount": 3320.0,
        },
        {
            "order_id": 2,
            "customer_id": 2,
            "order_date": date(2026, 2, 5),
            "status": "NEW",
            "total_amount": 980.0,
        },
        {
            "order_id": 3,
            "customer_id": 3,
            "order_date": date(2026, 2, 7),
            "status": "NEW",
            "total_amount": 1570.0,
        },
    ]


def build_order_items_rows() -> list[dict[str, object]]:
    return [
        {
            "order_item_id": 1,
            "order_id": 1,
            "product_id": 1,
            "quantity": 1,
            "unit_price": 3200.0,
            "line_amount": 3200.0,
        },
        {
            "order_item_id": 2,
            "order_id": 1,
            "product_id": 2,
            "quantity": 1,
            "unit_price": 120.0,
            "line_amount": 120.0,
        },
        {
            "order_item_id": 3,
            "order_id": 2,
            "product_id": 3,
            "quantity": 1,
            "unit_price": 980.0,
            "line_amount": 980.0,
        },
        {
            "order_item_id": 4,
            "order_id": 3,
            "product_id": 4,
            "quantity": 1,
            "unit_price": 1450.0,
            "line_amount": 1450.0,
        },
    ]


def build_dataset_frames(spark):
    return {
        "customers": spark.createDataFrame(build_customers_rows()),
        "products": spark.createDataFrame(build_products_rows()),
        "orders": spark.createDataFrame(build_orders_rows()),
        "order_items": spark.createDataFrame(build_order_items_rows()),
    }
