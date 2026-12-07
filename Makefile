# **************************************************************************** #
#                               call me maybe                                  #
# **************************************************************************** #

PYTHON		= uv run python
MODULE		= src

ARGS		?=

MYPY_FLAGS	:= --warn-return-any --warn-unused-ignores --ignore-missing-imports \
				--disallow-untyped-defs --check-untyped-defs

all: install

check-uv:
	@command -v uv > /dev/null 2> /dev/null || { \
		echo "Error: uv is not installed."; \
		echo "Install it with: curl -LsSf https://astral.sh/uv/install.sh | sh"; \
		exit 1; \
	}

install: check-uv
	uv sync

run: check-uv
	$(PYTHON) -m $(MODULE) $(ARGS)

debug: check-uv
	$(PYTHON) -m pdb -m $(MODULE) $(ARGS)

lint: check-uv
	uv run flake8 $(MODULE)
	uv run mypy $(MODULE) $(MYPY_FLAGS)

lint-strict: check-uv
	uv run flake8 $(MODULE)
	uv run mypy $(MODULE) --strict

clean:
	find . -path ./.venv -prune -o -type d -name "__pycache__" -exec rm -rf {} +
	find . -path ./.venv -prune -o -type f -name "*.py[co]" -exec rm -f {} +
	rm -rf .mypy_cache .pytest_cache

fclean: clean
	rm -rf .venv

.PHONY: all install run debug clean fclean lint lint-strict check-uv