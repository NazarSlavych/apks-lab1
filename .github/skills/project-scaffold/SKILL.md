---
name: project-scaffold
description: Створює мінімальний кросплатформний Python Hello World — структуру каталогів, вихідний код, README і .gitignore. Використовувати в команді /create-project або коли проєкт ще не має src/.
---

# Skill: project-scaffold

## Коли застосовувати
- Репозиторій порожній або в ньому немає `src/hello_app/`.
- Користувач запустив `/create-project` або `/init`.

## Вхідні дані
| Параметр | Значення за замовчуванням |
|---|---|
| `language` | `python` |
| `project_name` | `hello` |
| `package_name` | `hello_app` |
| `author` | Славич Назар Миколайович, КІ-406 |
| `variant` | 2 (номер у списку групи — 20) |

## Результат (файли, які мають з'явитися)
```
src/hello_app/__init__.py      # версія пакета: __version__ = "1.0.0"
src/hello_app/core.py          # функції add(a, b) і greet(name="World")
src/hello_app/__main__.py      # main(): друкує greet() і повертає 0
src/hello.py                   # точка входу для PyInstaller: викликає hello_app.__main__.main()
README.md                      # ПІП, група, варіант, опис, як запустити агента і проєкт
.gitignore                     # див. нижче
docs/                          # каталог для architecture.md, usage.md, ai-log.md
```

### Вимоги до коду
- `add(a: int, b: int) -> int` повертає `a + b`.
- `greet(name: str = "World") -> str` повертає `f"Hello, {name}!"`.
- `main(argv=None) -> int`: якщо передано аргумент — вітає його (`hello Nazar` → `Hello, Nazar!`),
  інакше друкує `Hello, World!`; додатково друкує рядок
  `Platform: <platform.system()> | Python <версія>` — це дає різний вивід на різних ОС.
- Лише стандартна бібліотека, без сторонніх залежностей у runtime.
- Type hints і короткі docstrings українською.

### Обов'язковий вміст `.gitignore` (кожен рядок рівно один раз)
```
# Python
__pycache__/
*.py[cod]
.pytest_cache/
# Virtual environment
.venv/
# Build output
build/
dist/
*.spec
# IDE / OS
.vscode/settings.json
.idea/
.DS_Store
# Secrets
.env
*.pem
*.key
```

## Перевірка
```bash
# Linux/macOS
PYTHONPATH=src python3 -m hello_app          # → Hello, World!
python3 src/hello.py Nazar                   # → Hello, Nazar!
```
```bat
:: Windows
set PYTHONPATH=src && python -m hello_app
```
Успіх: обидві команди завершуються з кодом 0 і друкують очікуване привітання.

## Ідемпотентність
- Якщо файл існує і містить потрібні функції — не перезаписувати.
- У `.gitignore` додавати лише відсутні рядки, наявні не дублювати.
- README оновлювати тільки якщо в ньому немає розділів «Автор», «Запуск агента», «Запуск проєкту».

## Приклад
**Вхід:** `/create-project` у порожньому репозиторії.
**Очікуваний результат:** створено 6 файлів зі списку вище; `python3 src/hello.py` друкує
`Hello, World!` та рядок `Platform: ...`.

## Типовий сценарій помилки
| Симптом | Причина | Дія |
|---|---|---|
| `ModuleNotFoundError: No module named 'hello_app'` | не встановлено `PYTHONPATH=src` або `src/hello.py` не додає `src` до `sys.path` | у `src/hello.py` імпортувати пакет відносно власного каталогу (`sys.path.insert(0, os.path.dirname(__file__))`) |
| `python3: command not found` на Windows | на Windows команда — `python` або `py` | використовувати `python` у `.bat`-скриптах |
