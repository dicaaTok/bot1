import json

from main import ORDERS_FILE


def load_orders():
    try:
        with open(ORDERS_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        return []  # если файла нет, возвращаем пустой список
