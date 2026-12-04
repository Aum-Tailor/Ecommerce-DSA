
import json
from pathlib import Path


# Get the project's data directory
DATA_DIR = Path(__file__).resolve().parent.parent / "data"


def load_json(filename):
    """
    Load records from a JSON file.

    Returns an empty list if the file does not exist
    or contains no data.
    """
    file_path = DATA_DIR / filename

    if not file_path.exists():
        return []

    if file_path.stat().st_size == 0:
        return []

    with open(file_path, "r", encoding="utf-8") as file:
        return json.load(file)


def save_json(filename, data):
    """
    Save records into a JSON file.
    """
    file_path = DATA_DIR / filename

    with open(file_path, "w", encoding="utf-8") as file:
        json.dump(
            data,
            file,
            indent=4,
            ensure_ascii=False
        )


def load_products():
    """
    Load product records and return them as a list.
    """
    return load_json("products.json")


def save_products(products):
    """
    Save product records into products.json.
    """
    save_json("products.json", products)


def load_orders():
    """
    Load order records and return them as a list.
    """
    return load_json("orders.json")


def save_orders(orders):
    """
    Save order records into orders.json.
    """
    save_json("orders.json", orders)
