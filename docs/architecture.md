# Архітектура

## Призначення

Агент `build-engineer` автоматизує створення та перевірку мінімального Python Hello World
для Windows, Linux і macOS. Його налаштування розділені між роллю агента, повторно
використовуваними skills і командами-оркестраторами.

## Агент, skills і команди

- `.github/agents/build-engineer.agent.md` визначає роль, дозволені шляхи, правила роботи з
  файлами, критерії успіху та формат звіту.
- `.github/skills/project-scaffold/SKILL.md`, `build-and-test/SKILL.md` і
  `github-actions/SKILL.md` описують відповідно Python-застосунок, локальне середовище
  збірки та багатоплатформний workflow.
- Команди в `.github/skills/<назва>/SKILL.md` задають окремі кроки: `git-init`,
  `create-project`, `create-build`, `create-actions`, `check` і `init`.
- `init` запускає послідовність `git-init → create-project → create-build → create-actions
  → check` і зупиняється при помилці кроку.

## Потік даних і збірки

`create-project` формує пакет у `src/hello_app/`, з точкою входу `src/hello.py`.
`create-build` додає pytest-тести та скрипти збірки. `ci.bat` / `ci.sh` встановлюють
залежності в `.venv/`, записують JUnit-звіт до `build/test-results.xml`, створюють
виконуваний файл у `build/dist/` і перевіряють його запуск. `create-actions` додає
workflow, який викликає ті самі скрипти у matrix для Ubuntu, Windows і macOS та зберігає
артефакти.

## Помилки й перевірка

Оркестратор зупиняється на першому невдалому кроці та має повідомити команду, код виходу,
діагностику й дію для виправлення. Команда `check` виконує структурну перевірку,
збірку, тести, smoke test виконуваного файлу й перевірку workflow та Git-артефактів.
Каталоги `.venv/`, `build/` і кеші не додаються до Git.

## Розташування інструкцій

VS Code Copilot читає агентів із `.github/agents/*.agent.md`, а skills і команди —
з `.github/skills/*/SKILL.md`.
