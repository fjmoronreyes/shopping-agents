# =========================================================
# shopping-agents — Development Makefile
# =========================================================

VENV_DIR = .venv
POETRY_LOCK_DIR = poetry.lock

# ------------------------
# HELP
# ------------------------
.PHONY: help
help:
	@echo ""
	@echo "Available commands:"
	@echo "  make env-create-linux      Create virtual environment and install dependencies (Linux/macOS)"
	@echo "  make env-create-windows    Create virtual environment and install dependencies (Windows)"
	@echo "  make env-install           Install dependencies in existing environment"
	@echo "  make env-remove            Remove the virtual environment"
	@echo "  make code-format           Run Ruff linter and code formatter"
	@echo "  make app-run               Run main application (placeholder)"
	@echo ""

# ------------------------
# ENVIRONMENT MANAGEMENT
# ------------------------
.PHONY: env-create-linux
env-create-linux:
	rm -rf $(VENV_DIR)
	rm -rf $(POETRY_LOCK_DIR)
	python3 -m venv $(VENV_DIR)
	. $(VENV_DIR)/bin/activate && \
		poetry config virtualenvs.create false && \
		poetry install --with dev
	@echo ""
	@echo "Environment created in $(VENV_DIR)"
	@echo "Activate with: source $(VENV_DIR)/bin/activate"

.PHONY: env-create-windows
env-create-windows:
	rmdir /s /q $(VENV_DIR) || exit 0
	rmdir /s /q $(POETRY_LOCK_DIR) || exit 0
	python -m venv $(VENV_DIR)
	poetry config virtualenvs.create false
	poetry install --with dev
	@echo ""
	@echo "Environment created in $(VENV_DIR)"
	@echo "Activate with: .\\.venv\\Scripts\\activate"

.PHONY: env-install
env-install:
	poetry install --with dev

.PHONY: env-remove
env-remove:
	rm -rf $(VENV_DIR)
	@echo "Virtual environment removed."

# ------------------------
# CODE QUALITY
# ------------------------
.PHONY: code-format
code-format:
	ruff check . --fix
	ruff format .

# ------------------------
# APPLICATION
# ------------------------
.PHONY: app-run
app-run:
	python src/main.py