---
name: create-actions
description: "Створює GitHub Actions workflow з matrix Windows/Linux/macOS за skill github-actions."
disable-model-invocation: true
---
# Command: /create-actions

Використай skill [github-actions](../github-actions/SKILL.md).

## Передумови
- Виконано `/create-build`: існують `ci.sh` і `ci.bat`, локальна збірка дала `CI PASSED`.

## Дії
1. Прочитати skill `github-actions` повністю.
2. Створити `.github/workflows/ci.yml` за розділом «Результат» skill. Якщо файл існує —
   звірити з вимогами і змінити лише відсутнє.
3. Переконатися, що YAML не містить `pip install`, `pytest`, `pyinstaller`, `secrets.`.
4. Виконати перевірку зі skill.

## Очікувані файли
`.github/workflows/ci.yml`

## Перевірка
```bash
python -c "import yaml; print(yaml.safe_load(open('.github/workflows/ci.yml'))['jobs']['build-test']['strategy']['matrix']['os'])"
```
Очікувано: `['ubuntu-latest', 'windows-latest', 'macos-latest']`.
(Без pyyaml — переглянути файл і переконатися, що всі три ОС є в `matrix.os`.)

## Повідомлення про помилку
- YAML не парситься → показати рядок і колонку помилки, виправити відступи.
- У YAML знайдено логіку збірки → перенести її в `ci.sh`/`ci.bat`.

Звіт подати у форматі з manifest агента. Нагадати користувачу: workflow запуститься
лише після `git push` у `develop`/`master` або відкриття PR — push виконує користувач.
