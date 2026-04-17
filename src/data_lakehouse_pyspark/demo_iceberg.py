from data_lakehouse_pyspark.data import build_dataset_frames
from data_lakehouse_pyspark.spark import build_iceberg_session


def run_iceberg_demo() -> None:
    spark = build_iceberg_session()
    try:
        spark.sql("CREATE NAMESPACE IF NOT EXISTS lakehouse.demo")
        for table_name in ["order_items", "orders", "products", "customers"]:
            spark.sql(f"DROP TABLE IF EXISTS lakehouse.demo.{table_name}")
        frames = build_dataset_frames(spark)
        for table_name, frame in frames.items():
            frame.createOrReplaceTempView(f"{table_name}_stage")
            spark.sql(
                f"""
                CREATE TABLE IF NOT EXISTS lakehouse.demo.{table_name} (
                    {", ".join(f"{field.name} {field.dataType.simpleString().upper()}" for field in frame.schema.fields)}
                ) USING iceberg
                """  # noqa: E501
            )
            spark.sql(f"INSERT INTO lakehouse.demo.{table_name} SELECT * FROM {table_name}_stage")

        spark.sql(
            """
            INSERT INTO lakehouse.demo.orders
            (order_id, customer_id, order_date, status, total_amount)
            VALUES (4, 4, DATE '2026-02-10', 'NEW', 2400.0)
            """
        )
        spark.sql(
            """
            INSERT INTO lakehouse.demo.order_items
            (order_item_id, order_id, product_id, quantity, unit_price, line_amount)
            VALUES (5, 4, 1, 1, 3200.0, 3200.0)
            """
        )
        spark.sql("UPDATE lakehouse.demo.products SET unit_price = 1350.0 WHERE product_id = 4")
        spark.sql("DELETE FROM lakehouse.demo.order_items WHERE order_item_id = 2")

        for table_name in ["customers", "products", "orders", "order_items"]:
            spark.table(f"lakehouse.demo.{table_name}").show(truncate=False)
    finally:
        spark.stop()


def main() -> None:
    run_iceberg_demo()


if __name__ == "__main__":
    main()
