"""Точка входу для створення виконуваного файлу."""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))

from hello_app.__main__ import main


if __name__ == "__main__":
    raise SystemExit(main())
