# Repository instructions

## Build and test

On Windows, run the full test/build/smoke-test cycle and launch the app with:

```bat
ci.bat
run.bat Nazar
```

On Linux or macOS:

```bash
bash ci.sh
./run.sh Nazar
```

The CI scripts create or reuse `.venv`, install `requirements-dev.txt`, run pytest,
build the one-file executable with PyInstaller, and check its greeting. To run one test
directly on Windows:

```powershell
.\.venv\Scripts\python.exe -m pytest tests/test_core.py::test_BasicAddition
```

With the virtual environment active on any platform, the equivalent is:

```bash
python -m pytest tests/test_core.py::test_BasicAddition
```

## Architecture

The Python package lives in `src/hello_app/`; `src/hello.py` is the PyInstaller entry
point. `pytest.ini` adds `src` to the import path and selects `tests/`. Runtime code uses
only the standard library; pytest and PyInstaller are development/build dependencies.

The build scripts are the shared interface for local and automated builds. The GitHub
Actions workflow runs them in a three-OS matrix and uploads the executable and JUnit
report; keep install, test, and packaging logic in `ci.bat` / `ci.sh`, not in workflow
steps.

Copilot's `build-engineer` agent is described in `.github/agents/`. Reusable skills and
commands are each stored in `.github/skills/<name>/SKILL.md`. `/init` orchestrates
`git-init`, `create-project`, `create-build`, `create-actions`, and `check` in that order.

## Repository conventions

- Keep the required `test_BasicAddition` test name and pytest tests under `tests/`.
- Keep `ci.bat` and `ci.sh` behavior aligned: venv, dependencies, tests, executable,
  then smoke test. Use Windows-native commands (`ci.bat`, `run.bat`) on Windows.
- Keep generated `.venv/`, `build/`, `dist/`, Python caches, and PyInstaller `.spec`
  files out of Git; `.gitignore` already covers them.
- Preserve the workflow's single matrix job and make it call the platform scripts rather
  than reproducing their build steps.
- Follow the agent manifest's file-scope restrictions when using `build-engineer`.
