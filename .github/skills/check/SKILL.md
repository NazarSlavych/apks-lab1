---
name: check
description: "Перевіряє структуру агента, конфігурацію, складання, тести та YAML workflow. Нічого не змінює."
disable-model-invocation: true
---
# Command: /check

**Ця команда нічого не створює і не змінює.** Заборонено редагувати будь-які файли під час
`/check`. Якщо знайдено проблему — лише повідомити й запропонувати команду для виправлення.

## Передумови
- Виконано `/create-actions` (для повної перевірки).
- На гілці `develop` без проєкту допускається часткова перевірка: `--agent-only`.

## Дії
1. Структура агента і проєкту (read-only скрипт skill `build-and-test`):
   ```bash
   python .github/skills/build-and-test/scripts/verify.py
   ```
2. Складання і тести:
   ```bash
   bash ci.sh            # Windows: ci.bat
   ```
3. У виводі pytest знайти `test_BasicAddition PASSED`.
4. Перевірити наявність `build/dist/hello` (або `hello.exe`) і запустити його.
5. YAML workflow: перевірка з skill `github-actions` (три ОС у matrix).
6. Git: `git status --short` — у списку не має бути `build/`, `.venv/`, `__pycache__/`.

## Очікувані файли
Нових файлів немає. Тимчасові результати лише в `build/` (ігнорується Git).

## Перевірка
Підсумкова таблиця:
| Перевірка | Результат |
|---|---|
| verify.py | OK / FAIL |
| ci.sh / ci.bat | OK / FAIL |
| test_BasicAddition | PASSED / FAILED |
| exe hello | OK / FAIL |
| ci.yml (3 ОС) | OK / FAIL |
| git clean від build/.venv | OK / FAIL |

Останній рядок звіту: `CHECK PASSED`, якщо всі пункти OK, інакше `CHECK FAILED: <пункти>`.

## Повідомлення про помилку
Для кожного FAIL: команда, код виходу, останні 10 рядків виводу, ймовірна причина
(з таблиць «Типовий сценарій помилки» відповідних skills) і яку команду запустити для виправлення.
Ніколи не писати `CHECK PASSED`, якщо хоча б одна перевірка не виконувалась.
