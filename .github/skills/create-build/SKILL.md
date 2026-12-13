---
name: create-build
description: "Створює venv-збірку, тести pytest (BasicAddition), ci.sh/ci.bat, run.sh/run.bat за skill build-and-test і запускає локальну збірку."
disable-model-invocation: true
---
# Command: /create-build

Використай skill [build-and-test](../build-and-test/SKILL.md).

## Передумови
- Виконано `/create-project`: існує `src/hello_app/core.py` з функцією `add`.

## Дії
1. Прочитати skill `build-and-test` повністю.
2. Створити (або мінімально доповнити) `requirements.txt`, `requirements-dev.txt`, `pytest.ini`.
3. Створити `tests/__init__.py`, `tests/test_core.py`, `tests/test_main.py`.
   Обов'язкова функція: `def test_BasicAddition(): assert add(2, 3) == 5`.
4. Створити `ci.sh` і `ci.bat` строго за порядком кроків зі skill.
5. Створити `run.sh` і `run.bat`: запускають `build/dist/hello[.exe] %*`, а якщо його немає —
   `.venv/.../python src/hello.py`; передають аргументи далі.
6. Запустити збірку для поточної ОС: `bash ci.sh` (Linux/macOS) або `ci.bat` (Windows).
7. Не додавати до Git `build/` і `.venv/`.

## Очікувані файли
`requirements.txt`, `requirements-dev.txt`, `pytest.ini`, `tests/__init__.py`,
`tests/test_core.py`, `tests/test_main.py`, `ci.sh`, `ci.bat`, `run.sh`, `run.bat`.
Артефакти (не в Git): `.venv/`, `build/dist/hello[.exe]`, `build/test-results.xml`.

## Перевірка
```bash
bash ci.sh            # Windows: ci.bat
./run.sh Nazar        # Windows: run.bat Nazar
```
Очікувано: усі тести `PASSED` (зокрема `test_BasicAddition`), рядок `CI PASSED`,
`Hello, Nazar!` від зібраного exe.

## Повідомлення про помилку
- Тест впав → показати назву тесту та assert, виправити **код**, а не тест.
- PyInstaller не встановився → перевірити інтернет/pip, показати лог `pip install`.

Звіт подати у форматі з manifest агента.
