# List all available recipes
_default:
    @just --list --unsorted

# Bootstrap dev environment: install pre-commit hooks and sync dependencies
[group('dev')]
bootstrap:
    uv tool install pre-commit
    uv sync
    pre-commit install --install-hooks

# Run pre-commit hooks on all files
[group('dev')]
lint:
    pre-commit run --all-files

# Run all checks before submitting a PR
[group('dev')]
pre-mr-check: lint typecheck-all mypy-self mypy-docs-snippets stubtest ext-test test

# Remove mypy cache
[group('dev')]
clean-cache:
    rm -rf .mypy_cache
    rm -rf .pytest_cache
    rm -rf .ruff_cache

# Run mypy on the internal python code.
[group('typecheck')]
mypy-self:
    uv run mypy ext scripts mypy_django_plugin
    uv run mypy --cache-dir=/dev/null --no-incremental django-stubs

# Run mypy on test cases (default), or on the given files
[group('typecheck')]
mypy *files="tests/assert_type":
    uv run mypy {{ files }}

# Run mypy on the snippets of the Django docs
[group('typecheck')]
mypy-docs-snippets:
    uv run mypy --config-file tests/docs_snippets/mypy.ini tests/docs_snippets

# Regenerate the snippets of the Django docs, after a Django bump or a stub fix
[group('typecheck')]
docs-snippets *args:
    uv run python scripts/docs_snippets.py {{ args }}

# Run pyright on test cases (default), or on the given files
[group('typecheck')]
pyright *files="tests/assert_type":
    uv run pyright {{ files }}

# Run pyrefly on test cases (default), or on the given files
[group('typecheck')]
pyrefly *files="tests/assert_type":
    uv run pyrefly check {{ files }}

# Run ty on test cases (default), or on the given files
[group('typecheck')]
ty *files="tests/assert_type":
    uv run ty check {{ files }}

# Run all typecheckers on test cases (default), or on the given files
[group('typecheck')]
typecheck-all *files="tests/assert_type":
    #!/usr/bin/env bash
    failed=()
    for checker in pyrefly ty pyright mypy; do
        printf '=================================== %s ===================================\n' "$checker"
        just "$checker" {{ files }} || failed+=("$checker")
    done
    [[ ${#failed[@]} -eq 0 ]] || { echo "Failed: ${failed[*]}"; exit 1; }

# Run pytest tests
[group('test')]
test +args="-n auto tests":
    uv run pytest {{ args }}

# Run stubtest to check stubs match runtime
[group('test')]
stubtest *args:
    uv run ./scripts/stubtest.sh {{ args }}

# Run django-stubs-ext tests
[group('test')]
ext-test:
    uv run pytest ext

# Build all packages
[group('build')]
build:
    uv build --all-packages

# Check that uv.lock is up to date
[group('build')]
lock-check:
    uv lock --check
