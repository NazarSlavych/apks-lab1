---
name: create-project
description: "Створює початковий Python Hello World за skill project-scaffold."
disable-model-invocation: true
---
# Command: /create-project

Використай skill [project-scaffold](../project-scaffold/SKILL.md).

## Передумови
- Виконано `/git-init` (є `.gitignore`).
- Python 3.10+ (`python3 --version` або `python --version` на Windows).

## Дії
1. Прочитати skill `project-scaffold` повністю.
2. Для кожного файлу з розділу «Результат» skill: якщо файлу немає — створити;
   якщо є і відповідає вимогам — залишити без змін; якщо не відповідає — мінімально виправити.
3. Створити каталог `docs/`, якщо його немає.
4. Створити або доповнити `README.md` розділами: «Автор» (Славич Назар Миколайович, КІ-406,
   варіант 2), «Опис», «Запуск агента», «Запуск проєкту», «Структура».
5. Виконати перевірку зі skill.

## Очікувані файли
`src/hello_app/__init__.py`, `src/hello_app/core.py`, `src/hello_app/__main__.py`,
`src/hello.py`, `README.md`, `.gitignore`, `docs/`

## Перевірка
```bash
python3 src/hello.py          # Windows: python src\hello.py
python3 src/hello.py Nazar
```
Очікувано: `Hello, World!` / `Hello, Nazar!` і рядок `Platform: ...`, код виходу 0.

## Повідомлення про помилку
- `ModuleNotFoundError` → див. «Типовий сценарій помилки» skill `project-scaffold`.
- Python < 3.10 → «Потрібен Python 3.10 або новіший».

Звіт подати у форматі з manifest агента.
