import shutil

from data_lakehouse_pyspark.config import DELTA_WAREHOUSE_DIR
from data_lakehouse_pyspark.data import build_dataset_frames
from data_lakehouse_pyspark.spark import build_delta_session


def run_delta_demo() -> None:
    spark = build_delta_session()
    try:
        shutil.rmtree(DELTA_WAREHOUSE_DIR / "delta_lakehouse.db", ignore_errors=True)
        spark.sql("CREATE DATABASE IF NOT EXISTS delta_lakehouse")
        for table_name in ["customers", "products", "orders", "order_items"]:
            spark.sql(f"DROP TABLE IF EXISTS delta_lakehouse.{table_name}")

        frames = build_dataset_frames(spark)
        for table_name, frame in frames.items():
            columns_sql = ", ".join(
                f"{field.name} {field.dataType.simpleString().upper()}"
                for field in frame.schema.fields
            )
            spark.sql(
                f"""
                CREATE TABLE delta_lakehouse.{table_name} (
                    {columns_sql}
                ) USING delta
                """
            )
            frame.createOrReplaceTempView(f"{table_name}_stage")
            spark.sql(
                f"INSERT OVERWRITE delta_lakehouse.{table_name} SELECT * FROM {table_name}_stage"
            )

        spark.sql(
            "INSERT INTO delta_lakehouse.orders VALUES (4, 4, DATE '2026-02-10', 'NEW', 2400.0)"
        )
        spark.sql("INSERT INTO delta_lakehouse.order_items VALUES (5, 4, 1, 1, 3200.0, 3200.0)")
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
