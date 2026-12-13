---
name: git-init
description: "Перевіряє Git-репозиторій, створює або доповнює .gitignore, показує стан Git."
disable-model-invocation: true
---
# Command: /git-init

## Передумови
- Встановлено `git` (`git --version`).
- Робочий каталог — корінь репозиторію (там, де `.github/`).

## Дії
1. Виконати `git rev-parse --is-inside-work-tree`. Якщо це не репозиторій — виконати `git init -b master`.
   Якщо репозиторій уже є — **нічого не ініціалізувати повторно**.
2. Показати поточну гілку: `git branch --show-current`.
3. Створити `.gitignore`, якщо його немає, з вмістом із skill `project-scaffold`
   (розділ «Обов'язковий вміст .gitignore»). Якщо файл є — дописати лише **відсутні** рядки.
4. Показати `git status --short`.
5. Перевірити, що `build/`, `.venv/` не відстежуються: `git ls-files build .venv` має бути порожнім.
   Якщо щось відстежується — **не видаляти самостійно**, а запропонувати користувачу
   `git rm -r --cached <шлях>`.

## Очікувані файли
- `.gitignore`

## Перевірка
```bash
git rev-parse --is-inside-work-tree   # → true
git check-ignore build/ .venv/        # → обидва шляхи виведено
```

## Повідомлення про помилку
- `git: command not found` → «Встановіть Git і повторіть /git-init».
- `build/` відстежується → «build/ уже в індексі Git. Виконайте вручну: git rm -r --cached build».

Звіт подати у форматі з manifest агента.
