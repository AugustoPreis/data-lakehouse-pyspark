from datetime import date

from pyspark.sql.types import DateType, DoubleType, LongType, StringType, StructField, StructType

CUSTOMERS_SCHEMA = StructType(
    [
        StructField("customer_id", LongType(), False),
        StructField("full_name", StringType(), False),
        StructField("email", StringType(), False),
        StructField("city", StringType(), False),
        StructField("created_at", DateType(), False),
    ]
)

PRODUCTS_SCHEMA = StructType(
    [
        StructField("product_id", LongType(), False),
        StructField("product_name", StringType(), False),
        StructField("category", StringType(), False),
        StructField("unit_price", DoubleType(), False),
    ]
)

ORDERS_SCHEMA = StructType(
    [
        StructField("order_id", LongType(), False),
        StructField("customer_id", LongType(), False),
        StructField("order_date", DateType(), False),
        StructField("status", StringType(), False),
        StructField("total_amount", DoubleType(), False),
    ]
)

ORDER_ITEMS_SCHEMA = StructType(
    [
        StructField("order_item_id", LongType(), False),
        StructField("order_id", LongType(), False),
        StructField("product_id", LongType(), False),
        StructField("quantity", LongType(), False),
        StructField("unit_price", DoubleType(), False),
        StructField("line_amount", DoubleType(), False),
    ]
)


def build_customers_rows() -> list[tuple[object, ...]]:
    return [
        (1, "Ana Souza", "ana.souza@example.com", "São Paulo", date(2026, 1, 5)),
        (2, "Bruno Lima", "bruno.lima@example.com", "Campinas", date(2026, 1, 8)),
        (3, "Carla Mendes", "carla.mendes@example.com", "Belo Horizonte", date(2026, 1, 11)),
        (4, "Diego Rocha", "diego.rocha@example.com", "Curitiba", date(2026, 1, 18)),
    ]


def build_products_rows() -> list[tuple[object, ...]]:
    return [
        (1, "Notebook 14", "Tecnologia", 3200.0),
        (2, "Mouse Sem Fio", "Tecnologia", 120.0),
        (3, "Cadeira Ergonômica", "Escritório", 980.0),
        (4, "Monitor 27", "Tecnologia", 1450.0),
    ]


def build_orders_rows() -> list[tuple[object, ...]]:
    return [
        (1, 1, date(2026, 2, 2), "NEW", 3320.0),
        (2, 2, date(2026, 2, 5), "NEW", 980.0),
        (3, 3, date(2026, 2, 7), "NEW", 1570.0),
    ]


def build_order_items_rows() -> list[tuple[object, ...]]:
    return [
        (1, 1, 1, 1, 3200.0, 3200.0),
        (2, 1, 2, 1, 120.0, 120.0),
        (3, 2, 3, 1, 980.0, 980.0),
        (4, 3, 4, 1, 1450.0, 1450.0),
    ]


def build_dataset_frames(spark):
    return {
        "customers": spark.createDataFrame(build_customers_rows(), schema=CUSTOMERS_SCHEMA),
        "products": spark.createDataFrame(build_products_rows(), schema=PRODUCTS_SCHEMA),
        "orders": spark.createDataFrame(build_orders_rows(), schema=ORDERS_SCHEMA),
        "order_items": spark.createDataFrame(build_order_items_rows(), schema=ORDER_ITEMS_SCHEMA),
    }
