# Використання

## Команди Copilot

У VS Code відкрийте Copilot Chat, оберіть агента `build-engineer` і виконайте:

- `/init` — повний цикл від перевірки Git до тестів, збірки й workflow.
- `/check` — перевірка вже створеного проєкту без редагування файлів.

## Локально на Windows

З кореня репозиторію:

```bat
ci.bat
run.bat Nazar
```

`ci.bat` створює або повторно використовує `.venv`, запускає pytest, збирає
`build\dist\hello.exe` та перевіряє його запуск. `run.bat` запускає зібраний файл, а якщо
його ще немає — виконує `src\hello.py` через Python.

## Linux і macOS

```bash
bash ci.sh
./run.sh Nazar
```

Для локального тестування після встановлення dev-залежностей:

```bash
python -m pytest
python -m pytest tests/test_core.py::test_BasicAddition
```
