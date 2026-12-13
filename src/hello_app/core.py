"""Основна логіка застосунку."""


def add(a: int, b: int) -> int:
    """Повертає суму двох чисел."""
    return a + b


def greet(name: str = "World") -> str:
    """Формує привітання."""
    return f"Hello, {name}!"
