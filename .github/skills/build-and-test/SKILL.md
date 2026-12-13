---
name: build-and-test
description: Налаштовує venv, залежності, юніт-тести pytest (зокрема test_BasicAddition), скрипти ci.sh/ci.bat/run.sh/run.bat та збірку виконуваного файлу hello через PyInstaller. Використовувати в /create-build і для перевірки в /check.
---

# Skill: build-and-test

## Коли застосовувати
- Після `project-scaffold`, коли вже існує `src/hello_app/core.py`.
- У команді `/create-build` (створення) і `/check` (лише запуск перевірок).

## Вхідні дані
| Параметр | Значення |
|---|---|
| `venv_dir` | `.venv` |
| `build_dir` | `build` |
| `exe_name` | `hello` |
| `test_framework` | `pytest` |
| `python_min` | `3.10` |

## Результат
```
requirements.txt          # порожній runtime (коментар: "no runtime dependencies")
requirements-dev.txt      # pytest>=8, pyinstaller>=6
pytest.ini                # testpaths = tests, pythonpath = src, addopts = -v
tests/__init__.py
tests/test_core.py        # test_BasicAddition, test_AdditionWithNegative, test_GreetDefault, test_GreetName
tests/test_main.py        # test_MainPrintsHello (capsys), test_MainReturnsZero
ci.sh                     # Linux/macOS: повний цикл збірки
ci.bat                    # Windows: той самий цикл
run.sh / run.bat          # запуск зібраного hello (або з venv, якщо збірки ще немає)
```

### Що мають робити `ci.sh` і `ci.bat` (однаковий порядок кроків)
1. Надрукувати версію Python і ОС.
2. Створити `.venv`, якщо його немає (`python -m venv .venv`); якщо є — використати наявний.
3. Активувати venv, оновити pip, встановити `requirements-dev.txt`.
4. Створити `build/`, запустити
   `python -m pytest --junitxml=build/test-results.xml`.
   Якщо тести впали — **вийти з ненульовим кодом** і не збирати exe.
5. Зібрати exe:
   `python -m PyInstaller --onefile --name hello --distpath build/dist --workpath build/work --specpath build src/hello.py`
6. Smoke-тест: запустити `build/dist/hello` (`hello.exe` на Windows) і переконатися,
   що вивід містить `Hello, World!`. Інакше — ненульовий код.
7. Надрукувати `CI PASSED` і шлях до exe.

Вимоги до скриптів:
- `ci.sh`: `#!/usr/bin/env bash`, `set -euo pipefail`, команда Python береться з `PYTHON`
  (за замовчуванням `python3`), шлях до python у venv — `.venv/bin/python`.
- `ci.bat`: `@echo off`, `setlocal`, після кожного кроку `if errorlevel 1 exit /b 1`,
  шлях до python у venv — `.venv\Scripts\python.exe`, команда Python — `python`.
- Скрипти **не видаляють** нічого, крім вмісту `build/` перед новою збіркою.

## Перевірка
```bash
bash ci.sh          # Linux/macOS → останній рядок "CI PASSED"
```
```bat
ci.bat              :: Windows → "CI PASSED"
```
Додатково в `/check`: у виводі pytest є рядок `test_BasicAddition PASSED`,
існує `build/dist/hello` або `build/dist/hello.exe`, `build/test-results.xml` існує.

Для перевірки структури агента й проєкту є скрипт цього skill (він нічого не змінює):
```bash
python .github/skills/build-and-test/scripts/verify.py
```

## Ідемпотентність
- Повторний запуск `ci.sh` використовує наявний `.venv` і перезбирає лише `build/`.
- Залежності в `requirements-dev.txt` не дублювати.
- Наявні тести не перезаписувати; додавати лише відсутні тестові функції.

## Приклад
**Вхід:** `/create-build` після `/create-project`.
**Очікуваний результат:** `bash ci.sh` → 6 passed, файл `build/dist/hello`, рядок `CI PASSED`.

## Типовий сценарій помилки
| Симптом | Причина | Дія |
|---|---|---|
| `ModuleNotFoundError: hello_app` у pytest | немає `pythonpath = src` у `pytest.ini` | додати рядок у `[pytest]` |
| `ci.sh: Permission denied` | немає біта виконання | запускати як `bash ci.sh` або `git update-index --chmod=+x ci.sh` |
| `test_BasicAddition FAILED` | змінено `add()` | виправити код, **не тест**; тест не вимикати |
| на Windows `'.venv\bin\python' is not recognized` | використано Unix-шлях | на Windows — `.venv\Scripts\python.exe` |
