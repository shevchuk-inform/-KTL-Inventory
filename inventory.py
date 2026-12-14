"""Облік техніки за унікальними інвентарними номерами. Ціни в цілих гривнях."""


def add(items: dict, code: str, price: int) -> None:
    """Додати пристрій. Порожній або повторний номер і некоректна ціна спричиняють ValueError."""
    code = code.strip()
    if not code or code in items or type(price) is not int or price < 0:
        raise ValueError("Перевірте номер та ціну")
    items[code] = price


def total(items: dict) -> int:
    """Повернути сумарну вартість у гривнях або нуль для порожнього обліку."""
    return sum(items.values())


def remove(items: dict, code: str) -> int:
    """Вилучити пристрій і повернути ціну. Невідомий номер спричиняє KeyError."""
    return items.pop(code.strip())
