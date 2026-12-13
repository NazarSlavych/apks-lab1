# APKS Lab 1 — AI-агент для Python Hello World

[![CI](https://github.com/NazarSlavych/apks-lab1/actions/workflows/ci.yml/badge.svg)](https://github.com/NazarSlavych/apks-lab1/actions/workflows/ci.yml)

## Автор
| | |
|---|---|
| ПІП | Славич Назар Миколайович |
| Група | КІ-406 |
| Номер у списку | 20 (406CSAD20) |
| Варіант | 2 — Python, venv + скрипт запуску, pytest |
| GitHub | [NazarSlavych](https://github.com/NazarSlavych) |

## Опис
Репозиторій містить AI-агента для GitHub Copilot у VS Code (`build-engineer`), який за допомогою
трьох skills і шести commands генерує, складає, тестує та перевіряє мінімальний кросплатформний
застосунок Hello World на Python, а також налаштовує GitHub Actions для Windows, Linux і macOS.

## Запуск агента
1. Відкрити репозиторій у VS Code з увімкненим GitHub Copilot (план Copilot Student).
2. Відкрити Copilot Chat, обрати агента **build-engineer**.
3. Ввести `/init` — оркестратор виконає `/git-init → /create-project → /create-build → /create-actions → /check`.
4. Для окремої перевірки без змін — `/check`.

Детально: [docs/usage.md](docs/usage.md). Архітектура: [docs/architecture.md](docs/architecture.md).
Журнал роботи з AI: [docs/ai-log.md](docs/ai-log.md).

## Запуск проєкту
```bash
# Linux / macOS
bash ci.sh          # venv + залежності + тести + збірка build/dist/hello
./run.sh Nazar      # → Hello, Nazar!
```
```bat
:: Windows
ci.bat
run.bat Nazar
```

## Структура
```
.github/
  agents/build-engineer.agent.md     # manifest агента
  skills/*/SKILL.md                  # skills: project-scaffold, build-and-test, github-actions
                                     # commands (/name): git-init, create-project, create-build, create-actions, check, init
  workflows/ci.yml                   # CI: matrix ubuntu / windows / macos
src/hello_app/                       # вихідний код
tests/                               # pytest (test_BasicAddition та ін.)
docs/                                # architecture.md, usage.md, ai-log.md
ci.sh, ci.bat, run.sh, run.bat       # скрипти збірки та запуску
```
