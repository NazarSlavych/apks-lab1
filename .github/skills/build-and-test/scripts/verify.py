#!/usr/bin/env python3
"""Read-only перевірка структури агента та проєкту (використовується командою /check).

Скрипт НІЧОГО не змінює в репозиторії: лише читає файли та виконує `git ls-files`.
Код виходу 0 — усі перевірки пройдено, 1 — є помилки.

Використання:
    python .github/skills/build-and-test/scripts/verify.py              # повна перевірка
    python .github/skills/build-and-test/scripts/verify.py --agent-only # лише файли агента (гілка develop)
"""
from __future__ import annotations

import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]

AGENT_FILE = ".github/agents/build-engineer.agent.md"
SKILLS = ["project-scaffold", "build-and-test", "github-actions"]
COMMANDS = ["git-init", "create-project", "create-build", "create-actions", "check", "init"]
INIT_ORDER = ["git-init", "create-project", "create-build", "create-actions", "check"]
PROJECT_FILES = [
    "src/hello_app/__init__.py", "src/hello_app/core.py", "src/hello_app/__main__.py",
    "src/hello.py", "tests/test_core.py", "pytest.ini", "requirements-dev.txt",
    "ci.sh", "ci.bat", "run.sh", "run.bat", ".github/workflows/ci.yml",
    "README.md", ".gitignore", "docs/architecture.md", "docs/usage.md", "docs/ai-log.md",
]
GITIGNORE_REQUIRED = ["build/", ".venv/", "__pycache__/", ".pytest_cache/", "dist/"]
FORBIDDEN_TRACKED = re.compile(r"^(build|dist|\.venv)/|__pycache__/|\.pytest_cache/|\.env$|\.pem$|\.key$")
SECRET_PATTERNS = re.compile(r"(ghp_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{20,}|AKIA[0-9A-Z]{16}|-----BEGIN [A-Z ]*PRIVATE KEY-----)")

results: list[tuple[bool, str]] = []


def check(ok: bool, message: str) -> bool:
    results.append((ok, message))
    return ok


def read(rel: str) -> str:
    path = ROOT / rel
    return path.read_text(encoding="utf-8") if path.is_file() else ""


def verify_agent() -> None:
    text = read(AGENT_FILE)
    check(bool(text), f"manifest існує: {AGENT_FILE}")
    for section in ["## Роль", "## Заборонені дії", "## Критерії успішного завершення", "## Правила роботи з файлами"]:
        check(section in text, f"manifest містить розділ «{section[3:]}»")

    for skill in SKILLS:
        rel = f".github/skills/{skill}/SKILL.md"
        body = read(rel)
        check(bool(body), f"skill існує: {rel}")
        for section in ["## Вхідні дані", "## Результат", "## Перевірка", "## Приклад", "## Типовий сценарій помилки"]:
            check(section in body, f"  {skill}: розділ «{section[3:]}»")

    for cmd in COMMANDS:
        rel = f".github/skills/{cmd}/SKILL.md"
        body = read(rel)
        if not body:
            rel = f".github/prompts/{cmd}.prompt.md"
            body = read(rel)
        check(bool(body), f"command існує: {rel}")
        if cmd != "init":
            for section in ["## Передумови", "## Дії", "## Очікувані файли", "## Перевірка", "## Повідомлення про помилку"]:
                check(section in body, f"  {cmd}: розділ «{section[3:]}»")

    init = read(".github/skills/init/SKILL.md")
    positions = [init.find(f"/{c}") for c in INIT_ORDER]
    check(all(p >= 0 for p in positions) and positions == sorted(positions),
          "init викликає команди в порядку: " + " → ".join(INIT_ORDER))


def verify_project() -> None:
    for rel in PROJECT_FILES:
        check((ROOT / rel).is_file(), f"файл проєкту: {rel}")

    tests = read("tests/test_core.py")
    check("def test_BasicAddition" in tests, "тест test_BasicAddition присутній")

    workflow = read(".github/workflows/ci.yml")
    for os_name in ["ubuntu-latest", "windows-latest", "macos-latest"]:
        check(os_name in workflow, f"ci.yml: matrix містить {os_name}")
    check("pull_request" in workflow and "push" in workflow, "ci.yml: тригери push і pull_request")
    check("develop" in workflow and "master" in workflow, "ci.yml: гілки develop і master")
    check("ci.sh" in workflow and "ci.bat" in workflow, "ci.yml: викликає ci.sh і ci.bat")
    check(not re.search(r"pip install|pytest|pyinstaller", workflow, re.I),
          "ci.yml: немає логіки збірки (лише виклик скриптів)")
    check("secrets." not in workflow, "ci.yml: не використовує secrets")

    gitignore = [line.strip() for line in read(".gitignore").splitlines()]
    for entry in GITIGNORE_REQUIRED:
        check(entry in gitignore, f".gitignore містить {entry}")
    duplicates = {l for l in gitignore if l and not l.startswith("#") and gitignore.count(l) > 1}
    check(not duplicates, ".gitignore без дублікатів" + (f" (дублі: {sorted(duplicates)})" if duplicates else ""))


def verify_git() -> None:
    try:
        tracked = subprocess.run(["git", "ls-files"], cwd=ROOT, capture_output=True,
                                 text=True, check=True).stdout.splitlines()
    except (OSError, subprocess.CalledProcessError):
        check(False, "git ls-files виконується (це git-репозиторій)")
        return
    bad = [f for f in tracked if FORBIDDEN_TRACKED.search(f)]
    check(not bad, "у Git немає build/.venv/кешів/секретних файлів" + (f": {bad[:5]}" if bad else ""))

    leaked = []
    for rel in tracked:
        path = ROOT / rel
        if path.is_file() and path.stat().st_size < 1_000_000:
            try:
                if SECRET_PATTERNS.search(path.read_text(encoding="utf-8", errors="ignore")):
                    leaked.append(rel)
            except OSError:
                pass
    check(not leaked, "у файлах немає токенів/ключів" + (f": {leaked}" if leaked else ""))


def main() -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")  # кирилиця в консолі Windows
    agent_only = "--agent-only" in sys.argv
    verify_agent()
    if not agent_only:
        verify_project()
    verify_git()

    for ok, message in results:
        print(f"[{'OK ' if ok else 'FAIL'}] {message}")
    failed = sum(not ok for ok, _ in results)
    print(f"\n{len(results) - failed}/{len(results)} перевірок пройдено")
    print("VERIFY PASSED" if not failed else "VERIFY FAILED")
    return 0 if not failed else 1


if __name__ == "__main__":
    sys.exit(main())
