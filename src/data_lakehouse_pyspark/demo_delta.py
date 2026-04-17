from data_lakehouse_pyspark.data import build_dataset_frames
from data_lakehouse_pyspark.spark import build_delta_session


def run_delta_demo() -> None:
    spark = build_delta_session()
    try:
        spark.sql("CREATE DATABASE IF NOT EXISTS delta_lakehouse")
        frames = build_dataset_frames(spark)
        for table_name, frame in frames.items():
            frame.write.format("delta").mode("overwrite").saveAsTable(
                f"delta_lakehouse.{table_name}"
            )

        spark.sql(
            """
            INSERT INTO delta_lakehouse.orders
            (order_id, customer_id, order_date, status, total_amount)
            VALUES (4, 4, DATE '2026-02-10', 'NEW', 2400.0)
            """
        )
        spark.sql(
            """
            INSERT INTO delta_lakehouse.order_items
            (order_item_id, order_id, product_id, quantity, unit_price, line_amount)
            VALUES (5, 4, 1, 1, 3200.0, 3200.0)
            """
        )
        spark.sql("UPDATE delta_lakehouse.orders SET status = 'SHIPPED' WHERE order_id = 1")
        spark.sql("DELETE FROM delta_lakehouse.order_items WHERE order_item_id = 2")

        for table_name in ["customers", "products", "orders", "order_items"]:
            spark.table(f"delta_lakehouse.{table_name}").show(truncate=False)
    finally:
        spark.stop()


def main() -> None:
    run_delta_demo()


if __name__ == "__main__":
    main()
