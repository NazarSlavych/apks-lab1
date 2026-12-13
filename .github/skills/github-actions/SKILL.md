---
name: github-actions
description: Створює .github/workflows/ci.yml з однією job і matrix для ubuntu-latest, windows-latest, macos-latest; workflow лише викликає ci.sh / ci.bat і зберігає exe та результати тестів як artifacts. Використовувати в /create-actions.
---

# Skill: github-actions

## Коли застосовувати
- Після `build-and-test`, коли `ci.sh` і `ci.bat` уже існують і локально дають `CI PASSED`.
- Команда `/create-actions` або `/init`.

## Вхідні дані
| Параметр | Значення |
|---|---|
| `workflow_file` | `.github/workflows/ci.yml` |
| `branches` | `develop`, `master` |
| `os_matrix` | `ubuntu-latest`, `windows-latest`, `macos-latest` |
| `python_version` | `3.12` |

## Результат
Файл `.github/workflows/ci.yml`, у якому:
1. `name: CI`
2. Тригери: `push` і `pull_request` на гілки `develop` і `master`, плюс `workflow_dispatch`.
3. `permissions: contents: read` (мінімальні права, без секретів).
4. **Одна** job `build-test` з `strategy.matrix.os` = три ОС і `fail-fast: false`.
5. `name` job: `Build & Test (${{ matrix.os }})` — щоб у UI було видно ОС.
6. Кроки:
   - `actions/checkout@v4`
   - `actions/setup-python@v5` з `python-version: "3.12"` (конфігурація середовища)
   - **Linux/macOS:** `bash ci.sh` (`if: runner.os != 'Windows'`)
   - **Windows:** `ci.bat` з `shell: cmd` (`if: runner.os == 'Windows'`)
   - `actions/upload-artifact@v4` з `if: always()`: ім'я `hello-${{ matrix.os }}`,
     шляхи `build/dist/` і `build/test-results.xml`.
7. **Жодної логіки збірки в YAML** — ні `pip install`, ні `pytest`, ні `pyinstaller`.
   Лише виклик скриптів.

## Перевірка
```bash
python -c "import yaml,sys; d=yaml.safe_load(open('.github/workflows/ci.yml')); print(d['jobs']['build-test']['strategy']['matrix']['os'])"
```
(якщо `pyyaml` недоступний — `verify.py` перевіряє файл текстовим пошуком).
Очікуємо: `['ubuntu-latest', 'windows-latest', 'macos-latest']`.
На GitHub: вкладка **Actions** → три зелені job-и, у кожної є artifact `hello-<os>`.

## Ідемпотентність
- Якщо `ci.yml` існує — порівняти з вимогами вище, змінити лише відсутні частини.
- Не створювати другий workflow-файл з тією самою метою.

## Приклад
**Вхід:** `/create-actions`.
**Очікуваний результат:** один файл `ci.yml` ~40 рядків; після push у `develop`
у вкладці Actions з'являються три job-и `Build & Test (ubuntu-latest)` тощо.

## Типовий сценарій помилки
| Симптом | Причина | Дія |
|---|---|---|
| На Windows `bash: ci.bat: command not found` | для Windows не вказано `shell: cmd` | додати `shell: cmd` до кроку Windows |
| `ci.sh: Permission denied` на ubuntu/macos | файл без біта виконання | викликати `bash ci.sh`, а не `./ci.sh` |
| Workflow не стартує | гілка називається `main`, а не `master` | перевірити назви гілок у `on.push.branches` |
| Artifact порожній | збірка впала до PyInstaller | дивитись лог кроку `ci.sh` / `ci.bat`, виправити причину |
