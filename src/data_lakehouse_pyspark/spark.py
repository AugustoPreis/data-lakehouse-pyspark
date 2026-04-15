from delta import configure_spark_with_delta_pip  # type: ignore
from pyspark.sql import SparkSession  # type: ignore

from data_lakehouse_pyspark.config import (
    DELTA_WAREHOUSE_DIR,
    ICEBERG_WAREHOUSE_DIR,
    ensure_runtime_directories,
)

ICEBERG_RUNTIME_PACKAGE = "org.apache.iceberg:iceberg-spark-runtime-3.5_2.12:1.5.2"


def build_delta_session(app_name: str = "DataLakehouseDelta") -> SparkSession:
    ensure_runtime_directories()
    builder = (
        SparkSession.builder.master("local[*]")
        .appName(app_name)
        .config("spark.sql.shuffle.partitions", "4")
        .config("spark.sql.warehouse.dir", str(DELTA_WAREHOUSE_DIR))
        .config("spark.sql.extensions", "io.delta.sql.DeltaSparkSessionExtension")
        .config(
            "spark.sql.catalog.spark_catalog", "org.apache.spark.sql.delta.catalog.DeltaCatalog"
        )
    )
    return configure_spark_with_delta_pip(builder).getOrCreate()


def build_iceberg_session(app_name: str = "DataLakehouseIceberg") -> SparkSession:
    ensure_runtime_directories()
    return (
        SparkSession.builder.master("local[*]")
        .appName(app_name)
        .config("spark.sql.shuffle.partitions", "4")
        .config("spark.sql.warehouse.dir", str(ICEBERG_WAREHOUSE_DIR))
        .config("spark.jars.packages", ICEBERG_RUNTIME_PACKAGE)
        .config(
            "spark.sql.extensions",
            "org.apache.iceberg.spark.extensions.IcebergSparkSessionExtensions",
        )
        .config("spark.sql.catalog.lakehouse", "org.apache.iceberg.spark.SparkCatalog")
        .config("spark.sql.catalog.lakehouse.type", "hadoop")
        .config("spark.sql.catalog.lakehouse.warehouse", str(ICEBERG_WAREHOUSE_DIR))
        .config("spark.sql.defaultCatalog", "lakehouse")
        .getOrCreate()
    )
