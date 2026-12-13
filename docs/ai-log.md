# Журнал взаємодії з AI

**Інструменти:**
- проєктування агента (manifest, skills, commands) — AI-асистент Claude (Anthropic) за вимогами методичних вказівок;
- виконання агента — GitHub Copilot Chat у VS Code 1.149 (Copilot Fusion → модель GPT-6 Luna), harness Copilot, агент `build-engineer`.

| № | Дата/час | Запит (команда) | Ключова відповідь / результат | Помилка | Рішення |
|---|---|---|---|---|---|
| 1 | 2026-11-21 | Спроєктувати агента build-engineer для варіанта 2 (Python, venv + скрипт запуску, pytest): manifest, 3 skills, 6 commands | `build-engineer.agent.md`, skills `project-scaffold`, `build-and-test` (+ `verify.py`), `github-actions`, prompts `git-init` … `init` | — | перевірено прогоном еталонного сценарію: 89/89, 6 тестів, exe зібрано |
| 2 | 2026-12-13 13:24 | Відкриття репозиторію у VS Code | Copilot: «6 workspace customizations need an update to keep working» | новий runtime Copilot не підтримує `.prompt.md`; після міграції в `.github/skills/<cmd>/SKILL.md` посилання в `init`, `create-*` і `verify.py` вказували на старі шляхи | виконано Migrate (Convert Prompt to Skills); застарілі посилання доручено виправити агенту в першому запиті |
| 3 | 2026-12-13 13:33 | `/init` + інструкція виправити наслідки міграції | Copilot виправив 6 файлів (+15 −12), `verify.py --agent-only` → 57/57; кроки git-init, create-project, create-build, create-actions, check — SUCCESS; 26 файлів, +411 −12, 41 крок за 3 хв 29 с | — | зміни переглянуто й прийнято (Keep) |
| 4 | 2026-12-13 13:36 | крок `/create-actions`: перевірка YAML | `python -c "import yaml; …"` | `ModuleNotFoundError: No module named 'yaml'` — PyYAML не встановлено у venv | агент перейшов на текстову перевірку workflow, передбачену в skill `github-actions`, без додавання нових залежностей |
| 5 | 2026-12-13 13:38 | крок `/check`: запуск `run.bat Nazar` | агент виявив, що `run.bat` повертав код завершення зсередини блоку в дужках, де `%errorlevel%` розкривається завчасно | неправильний код виходу `run.bat` | Copilot переписав `run.bat` через мітки `goto` (+10 −9), повторна перевірка успішна |
| 6 | 2026-12-13 | `/check` (фінальна перевірка) | `verify.py` 89/89, `ci.bat`: 6 passed, `test_BasicAddition PASSED`, `CI PASSED`, `run.bat Nazar` → `Hello, Nazar!` | — | — |
| 7 | 2026-12-13 | Демонстрація зламаної перевірки: `add()` повертає `a - b` | `ci.bat` → `test_BasicAddition FAILED`, код виходу 1, exe не збирається | навмисна помилка | код повернуто (`git checkout`), `CI PASSED` |
| 8 | 2026-12-13 | Push у `feature/hello-python`, PR `lab1/finish` у `develop` | GitHub Actions: Build & Test на ubuntu-latest, windows-latest, macos-latest | — | — |

## Записи запусків /init

| Дата | Команда | Результати кроків | Помилки та виправлення |
|---|---|---|---|
| 2026-12-13 | `/init` | Міграцію skills перевірено: 57/57; `git-init`, `create-project`, `create-build`, `create-actions`, `check` — SUCCESS; повна перевірка: 89/89; `ci.bat`: 6 тестів PASSED, `CI PASSED`; `run.bat Nazar` — очікуване привітання. | PyYAML не встановлений, тому перевірку YAML через `yaml.safe_load` замінено текстовою перевіркою зі skill; у `run.bat` виправлено повернення коду виходу; залежності проєкту не змінювали. |
