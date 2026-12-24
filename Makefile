# Developer commands for this repo. Run them from the repo root. `make help` lists them.
# They use the code in fde-impromptu-coach/ and never change ~/FDE-Impromptu or launchd.
# They work with GNU Make 3.81, the macOS default.

SHELL := /bin/bash
SKILL := fde-impromptu-coach
# The venv on the Mac has the packages from requirements.txt. Elsewhere use python3 or PYTHON=...
PYTHON ?= $(shell if [ -x "$$HOME/FDE-Impromptu/venv/bin/python" ]; then echo "$$HOME/FDE-Impromptu/venv/bin/python"; else echo python3; fi)
LOG ?= $(CURDIR)/.test-output.log
PY39_VENV ?= $(CURDIR)/.venv-py39

.PHONY: help test test-one py39 sandbox bundle

help:
	@echo "make test                  run the whole suite once; the full output is in .test-output.log"
	@echo "make test-one T=stage      run one module (scripts/tests/test_stage.py)"
	@echo "make py39                  run the whole suite under Python 3.9 (needs uv)"
	@echo "make sandbox ARGS='stage status --json' [NOW=2026-11-07T08:00:00] [ANSWERS='Start now,Later']"
	@echo "                           run one fde-coach command in a temporary dry-run home"
	@echo "make bundle                build the release bundle from the last commit, in dist/"
	@echo "Python: $(PYTHON) (change it with PYTHON=...)"

# Shows the failing tests and the summary, and keeps the rest (with tracebacks) in $(LOG).
test:
	@cd $(SKILL) && FDE_COACH_DRYRUN=1 "$(PYTHON)" -m unittest discover -s scripts/tests > "$(LOG)" 2>&1; \
	status=$$?; \
	grep -E '^(ERROR|FAIL):' "$(LOG)" || true; \
	tail -n 3 "$(LOG)"; \
	echo "Full output with tracebacks: $(LOG)"; \
	exit $$status

test-one:
	@if [ -z "$(T)" ]; then echo "usage: make test-one T=stage   (runs scripts/tests/test_stage.py)"; exit 2; fi
	@cd $(SKILL) && FDE_COACH_DRYRUN=1 "$(PYTHON)" -m unittest discover -s scripts/tests -p "test_$(T).py" -v

py39:
	@command -v uv >/dev/null 2>&1 || { echo "make py39 needs uv (https://docs.astral.sh/uv/), or run: make test PYTHON=python3.9"; exit 2; }
	@if [ ! -x "$(PY39_VENV)/bin/python" ]; then \
	  uv python install -q 3.9 && uv venv -q -p 3.9 "$(PY39_VENV)" && \
	  uv pip install -q -p "$(PY39_VENV)/bin/python" -r $(SKILL)/requirements.txt; \
	fi
	@$(MAKE) --no-print-directory test PYTHON="$(PY39_VENV)/bin/python"

sandbox:
	@if [ -z "$(ARGS)" ]; then echo "usage: make sandbox ARGS='stage status --json' [NOW=...] [ANSWERS=...]"; exit 2; fi
	@PYTHON="$(PYTHON)" bash $(SKILL)/scripts/tools/sandbox.sh $(ARGS)

# The release workflow publishes these files when a version tag is pushed (see AGENTS.md, "Releasing").
bundle:
	@"$(PYTHON)" $(SKILL)/scripts/tools/release.py build --out dist
