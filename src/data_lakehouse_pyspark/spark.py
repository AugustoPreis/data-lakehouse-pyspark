import os
import re
import subprocess
from pathlib import Path

from delta import configure_spark_with_delta_pip  # type: ignore
from pyspark.sql import SparkSession  # type: ignore

from data_lakehouse_pyspark.config import (
    DELTA_WAREHOUSE_DIR,
    ICEBERG_WAREHOUSE_DIR,
    ensure_runtime_directories,
)

ICEBERG_RUNTIME_PACKAGE = "org.apache.iceberg:iceberg-spark-runtime-3.5_2.12:1.5.2"
MAX_SUPPORTED_JAVA_MAJOR = 21
JAVA_HOME_CANDIDATES = (
    "/usr/lib/jvm/java-21-openjdk-amd64",
    "/usr/lib/jvm/java-1.21.0-openjdk-amd64",
)


def _detect_java_major() -> int | None:
    try:
        process = subprocess.run(
            ["java", "-version"],
            check=False,
            capture_output=True,
            text=True,
        )
    except OSError:
        return None

    output_lines = (process.stderr or process.stdout).splitlines()
    if not output_lines:
        return None

    match = re.search(r'"(\d+)', output_lines[0])
    if not match:
        return None

    return int(match.group(1))


def _ensure_compatible_java_runtime() -> None:
    current_java_major = _detect_java_major()
    if current_java_major is not None and current_java_major <= MAX_SUPPORTED_JAVA_MAJOR:
        return

    for candidate in JAVA_HOME_CANDIDATES:
        if Path(candidate).is_dir():
            os.environ["JAVA_HOME"] = candidate
            candidate_bin = f"{candidate}/bin"
            current_path = os.environ.get("PATH", "")
            if not current_path.startswith(f"{candidate_bin}:"):
                os.environ["PATH"] = (
                    f"{candidate_bin}:{current_path}" if current_path else candidate_bin
                )
            return


def build_delta_session(app_name: str = "DataLakehouseDelta") -> SparkSession:
    _ensure_compatible_java_runtime()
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
    _ensure_compatible_java_runtime()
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
