---
agent: build-engineer
description: Оркестратор — послідовно виконує git-init, create-project, create-build, create-actions і check; зупиняється на першій помилці.
---

# Command: /init (orchestrator)

Виконай повний сценарій створення проєкту. Кожен крок — це окрема command; прочитай її файл
і виконай **повністю**, включно з її перевіркою.

## Передумови (перевірити до старту)
1. `git --version` — git встановлено.
2. `python3 --version` (Windows: `python --version`) — Python 3.10+.
3. Існують усі файли агента: `.github/agents/build-engineer.agent.md`,
   три skills у `.github/skills/`, prompts у `.github/prompts/`.
   Якщо чогось немає — зупинитись із повідомленням, що саме відсутнє.

## Порядок кроків
| № | Command | Файл | Вхід від попереднього кроку |
|---|---|---|---|
| 1 | `/git-init` | [git-init](git-init.prompt.md) | — |
| 2 | `/create-project` | [create-project](create-project.prompt.md) | `.gitignore` |
| 3 | `/create-build` | [create-build](create-build.prompt.md) | `src/hello_app/core.py` |
| 4 | `/create-actions` | [create-actions](create-actions.prompt.md) | `ci.sh`, `ci.bat`, `CI PASSED` |
| 5 | `/check` | [check](check.prompt.md) | усі файли попередніх кроків |

## Правила оркестрації
1. Після кожного кроку вивести короткий звіт: `Крок N/5 <command>: SUCCESS|FAILED`.
2. Якщо крок завершився `FAILED` — **зупинитися**, не запускати наступні кроки, показати
   причину й запропонувати виправлення. Не приховувати помилку і не «обходити» її.
3. Повторний запуск `/init` безпечний: кожна command ідемпотентна, тож наявні правильні
   файли залишаються `без змін`, а дублікати не створюються.
4. Після кроку 5 створити/оновити документацію:
   - `docs/architecture.md` — проблеми, які вирішує агент; skills; commands; дані між етапами;
     обробка помилок оркестратором; відповідність файлів ролям (VS Code Copilot використовує
     `.github/agents/*.agent.md`, `.github/prompts/*.prompt.md`, `.github/skills/*/SKILL.md`).
   - `docs/usage.md` — точні команди запуску агента (`/init`, `/check`) і локальної перевірки
     (`bash ci.sh`, `ci.bat`, `./run.sh`, `run.bat`).
   - `docs/ai-log.md` — **не перезаписувати**, а лише дописати внизу запис про цей запуск:
     дата, команда, результат кожного кроку, помилки та як їх виправлено.
   Після цього повторно запустити `python .github/skills/build-and-test/scripts/verify.py`.
5. Не виконувати `git commit` і `git push` — запропонувати користувачу команди для комітів.

## Фінальний звіт
```
## /init — підсумок
| Крок | Command | Статус | Файли |
|---|---|---|---|
| 1 | git-init | ... | ... |
| 2 | create-project | ... | ... |
| 3 | create-build | ... | ... |
| 4 | create-actions | ... | ... |
| 5 | check | ... | ... |
Загальний статус: SUCCESS лише якщо /check → CHECK PASSED
Запропоновані коміти: ...
```
