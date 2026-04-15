from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[2]

DATA_DIR = PROJECT_ROOT / "data"
LOGS_DIR = PROJECT_ROOT / "logs"
DELTA_WAREHOUSE_DIR = DATA_DIR / "delta_warehouse"
ICEBERG_WAREHOUSE_DIR = DATA_DIR / "iceberg_warehouse"


def ensure_runtime_directories() -> None:
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    LOGS_DIR.mkdir(parents=True, exist_ok=True)
    DELTA_WAREHOUSE_DIR.mkdir(parents=True, exist_ok=True)
    ICEBERG_WAREHOUSE_DIR.mkdir(parents=True, exist_ok=True)
