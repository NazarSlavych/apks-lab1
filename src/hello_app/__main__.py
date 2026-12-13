"""Точка входу для запуску пакета."""

import platform
import sys
from collections.abc import Sequence

from hello_app.core import greet


def main(argv: Sequence[str] | None = None) -> int:
    """Виводить привітання та інформацію про платформу."""
    arguments = list(sys.argv[1:] if argv is None else argv)
    name = arguments[0] if arguments else "World"
    print(greet(name))
    print(f"Platform: {platform.system()} | Python {platform.python_version()}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
