"""Regenerate `tests/docs_snippets` from the Python snippets of the Django documentation.

Run `just docs-snippets` after a Django version bump, or after a stub change that fixes a snippet.

Each doc page becomes a Django app, following the `tests/assert_type` convention:
`<app>/models.py` holds the page's models at module level, so that Django registers them,
and every other snippet inside a function, so that it is type-checked but never run.
A page that defines a model twice gets one more app per redefinition.

The errors mypy reports are written back as `# type: ignore[code]` comments.
They are the baseline: a stub fix shows up as removed ignores, a regression as a new error.
"""

from __future__ import annotations

import argparse
import ast
import io
import os
import re
import shutil
import subprocess
import sys
import tempfile
import textwrap
import tokenize
from collections import Counter, defaultdict
from dataclasses import dataclass, field
from functools import cached_property
from pathlib import Path
from typing import TYPE_CHECKING

import django

if TYPE_CHECKING:
    from collections.abc import Iterator

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "tests" / "docs_snippets"
# Release notes and contributor docs mostly show removed APIs and placeholders.
SKIPPED_SECTIONS = {"releases", "internals"}

DIRECTIVE = re.compile(r"^\s*\.\. ([\w+-]+)::\s*(.*)$")
DIRECTIVE_OPTION = re.compile(r"^\s*:[\w-]+:")
PYTHON = {"python", "python3", "py", "pycon", "default", ""}
ELIDED = re.compile(r"^\s*(# ?)?\.\.\.$", re.MULTILINE)
MYPY_ERROR = re.compile(r"(.+?):(\d+): error: .*\[([\w-]+)\]")

_Scope = (ast.FunctionDef, ast.AsyncFunctionDef, ast.Lambda, ast.ClassDef)
_Declaration = (ast.Import, ast.ImportFrom, ast.ClassDef, ast.FunctionDef, ast.Assign, ast.AnnAssign)


def indent_of(line: str) -> int:
    return len(line) - len(line.lstrip())


def literal_blocks(lines: list[str]) -> Iterator[tuple[int, str, list[str]]]:
    """Yield (first line number, language, lines) for each literal block of a reST page."""
    default = "default"
    for i, line in enumerate(lines):
        directive = DIRECTIVE.match(line)
        if directive:
            name, lang = directive.groups()
            if name == "highlight":
                default = lang
            if name not in {"code-block", "sourcecode"}:
                continue
        elif line.rstrip().endswith("::"):
            lang = default
        else:
            continue
        start = i + 1
        if directive:
            while start < len(lines) and DIRECTIVE_OPTION.match(lines[start]):
                start += 1
        while start < len(lines) and not lines[start].strip():
            start += 1
        if start == len(lines) or indent_of(lines[start]) <= indent_of(line):
            continue
        end = start
        while end < len(lines) and (not lines[end].strip() or indent_of(lines[end]) >= indent_of(lines[start])):
            end += 1
        yield start + 1, lang, lines[start:end]


def from_console(body: list[str]) -> list[str]:
    """Keep the statements of an interactive session, drop its output."""
    statements: list[str] = []
    in_statement = False
    for line in body:
        in_statement = line.startswith(">>>") or (in_statement and line.startswith("..."))
        if in_statement:
            statements.append(line[4:])
    return statements


def wrap(source: str, name: str, *, is_async: bool) -> str:
    return f"{'async ' if is_async else ''}def {name}():\n{textwrap.indent(source, '    ')}"


def compiles(source: str) -> bool:
    try:
        compile(source, "<snippet>", "exec", dont_inherit=True)
    except SyntaxError:
        return False
    return True


def leaves_function(node: ast.AST) -> bool:
    """Whether the code returns, raises or yields outside of a nested scope."""
    return any(
        isinstance(child, (ast.Return, ast.Raise, ast.Yield, ast.YieldFrom)) or leaves_function(child)
        for child in ast.iter_child_nodes(node)
        if not isinstance(child, _Scope)
    )


@dataclass(eq=False)
class Snippet:
    line: int
    source: str
    console: bool

    @cached_property
    def tree(self) -> ast.Module:
        return ast.parse(self.source)

    @cached_property
    def classes(self) -> set[str]:
        return {node.name for node in self.tree.body if isinstance(node, ast.ClassDef)}

    @cached_property
    def definitions(self) -> set[str]:
        return self.classes | {
            node.name for node in self.tree.body if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef))
        }

    @cached_property
    def is_async(self) -> bool:
        return not compiles(wrap(self.source, "f", is_async=False))

    @cached_property
    def is_standalone(self) -> bool:
        """Whether the code that follows it in a function would be unreachable."""
        return leaves_function(self.tree)

    def declares_models(self, known: set[str]) -> bool:
        """Whether the snippet can sit at module level, where it is run on import."""
        return (
            not self.console
            # GDAL is an optional system library, the result must not depend on it.
            and "django.contrib.gis" not in self.source
            # A model shown with `...` in place of its fields must not replace the full one.
            and not ELIDED.search(self.source)
            and all(
                isinstance(node, _Declaration) or (isinstance(node, ast.Expr) and isinstance(node.value, ast.Constant))
                for node in self.tree.body
            )
            and any(
                base == "Model" or base.startswith("models.") or base in known
                for node in self.tree.body
                if isinstance(node, ast.ClassDef)
                for base in map(ast.unparse, node.bases)
            )
        )


@dataclass
class App:
    module_level: list[Snippet] = field(default_factory=list)
    functions: list[list[Snippet]] = field(default_factory=lambda: [[]])

    @property
    def classes(self) -> set[str]:
        return {name for snippet in self.module_level for name in snippet.classes}

    def own_imports(self, snippet: Snippet) -> str:
        """Point the imports of the page's models, e.g. `from blog.models import Blog`, to this module.

        Left as is, they would shadow the registered models with `Any`.
        """
        lines = snippet.source.splitlines()
        for node in snippet.tree.body:
            if (
                isinstance(node, ast.ImportFrom)
                and not (node.module or "").startswith("django.")
                and {alias.name for alias in node.names} <= self.classes
            ):
                lines[node.lineno - 1] = re.sub(
                    r"from \S+ import", "from .models import", lines[node.lineno - 1], count=1
                )
        return "\n".join(lines) + "\n"


def parse_page(text: str, stats: Counter[str]) -> list[Snippet]:
    snippets: list[Snippet] = []
    for line, lang, body in literal_blocks(text.splitlines()):
        if lang not in PYTHON:
            continue
        body = textwrap.dedent("\n".join(body)).splitlines()
        console = any(row.startswith(">>>") for row in body)
        source = "\n".join(row.rstrip() for row in (from_console(body) if console else body)).strip("\n") + "\n"
        try:
            empty = not ast.parse(source).body
        except SyntaxError:
            continue
        if empty:
            continue
        if not any(compiles(wrap(source, "f", is_async=is_async)) for is_async in (False, True)):
            stats["snippets invalid inside a function"] += 1
            continue
        snippets.append(Snippet(line, source, console))
    return snippets


def build_apps(snippets: list[Snippet], demoted: set[int]) -> list[App]:
    apps = [App()]
    for snippet in snippets:
        app = apps[-1]
        if snippet.line not in demoted and snippet.declares_models(app.classes):
            if snippet.classes & app.classes:
                # A second version of a model: a new app, with the models it doesn't replace.
                app = App([kept for kept in app.module_level if not kept.classes & snippet.classes])
                apps.append(app)
            app.module_level.append(snippet)
        elif snippet.is_standalone:
            app.functions += [[snippet], []]
        else:
            if snippet.definitions & {name for other in app.functions[-1] for name in other.definitions}:
                app.functions.append([])
            app.functions[-1].append(snippet)
    return apps


def render(app: App, url: str, version: str) -> tuple[str, dict[int, range]]:
    """Return the module and, for each module level snippet, the lines it takes in it."""
    lines = [
        f"# Generated by `just docs-snippets` from the Django {version} documentation, do not edit.",
        "# Fragments rely on this import without showing it.",
        "from django.db import models",
    ]
    spans: dict[int, range] = {}
    for snippet in app.module_level:
        lines += ["", "", f"# {url}#L{snippet.line}"]
        spans[snippet.line] = range(len(lines) + 1, len(lines) + 1 + snippet.source.count("\n"))
        lines += snippet.source.splitlines()
    for function in filter(None, app.functions):
        body = "\n".join(f"# {url}#L{snippet.line}\n{app.own_imports(snippet)}" for snippet in function)
        is_async = any(snippet.is_async for snippet in function)
        lines += ["", "", *wrap(body, f"line_{function[0].line}", is_async=is_async).splitlines()]
    return "\n".join(lines) + "\n", spans


def import_failure(apps: list[str]) -> tuple[str, int] | None:
    """Import the apps under Django, return the app and `models.py` line that failed if any."""
    result = subprocess.run(
        [sys.executable, "-c", "import django; django.setup()"],
        cwd=ROOT,
        env={
            **os.environ,
            "DJANGO_SETTINGS_MODULE": "scripts.docs_snippets_settings",
            "DOCS_SNIPPETS_APPS": ",".join(f"tests.docs_snippets.{app}" for app in apps),
        },
        capture_output=True,
        text=True,
        check=False,
    )
    if result.returncode == 0:
        return None
    frames = re.findall(r'docs_snippets/(\w+)/models\.py", line (\d+)', result.stderr)
    return (frames[-1][0], int(frames[-1][1])) if frames else ("", 0)


def write_page(name: str, snippets: list[Snippet], url: str, version: str, stats: Counter[str]) -> None:
    demoted: set[int] = set()
    while True:
        apps = build_apps(snippets, demoted)
        names = [name if i == 0 else f"{name}_{i + 1}" for i in range(len(apps))]
        spans: dict[str, dict[int, range]] = {}
        for app_name, app in zip(names, apps, strict=True):
            (OUT / app_name).mkdir()
            (OUT / app_name / "__init__.py").touch()
            text, spans[app_name] = render(app, url, version)
            (OUT / app_name / "models.py").write_text(text)
        failure = import_failure(names) if any(app.module_level for app in apps) else None
        if failure is None:
            break
        # Not importable, e.g. for a name the page never defines: check it without running it.
        failed_app, failed_line = failure
        culprits = {line for line, span in spans.get(failed_app, {}).items() if failed_line in span}
        demoted |= culprits or {snippet.line for app in apps for snippet in app.module_level}
        for app_name in names:
            shutil.rmtree(OUT / app_name)
    stats["apps"] += len(apps)
    stats["snippets"] += len(snippets)
    stats["snippets run on import"] += len({snippet.line for app in apps for snippet in app.module_level})
    stats["snippets that failed to import"] += len(demoted)


def mypy_errors() -> dict[Path, dict[int, set[str]]]:
    result = subprocess.run(
        [sys.executable, "-m", "mypy", "--config-file", OUT / "mypy.ini", "--no-error-summary", OUT.relative_to(ROOT)],
        cwd=ROOT,
        capture_output=True,
        text=True,
        check=False,
    )
    errors: dict[Path, dict[int, set[str]]] = defaultdict(lambda: defaultdict(set))
    for line in result.stdout.splitlines():
        if match := MYPY_ERROR.fullmatch(line):
            errors[ROOT / match[1]][int(match[2])].add(match[3])
        elif ": error:" in line:
            raise SystemExit(f"mypy error without a code to ignore: {line}")
    if result.returncode and not errors:
        raise SystemExit(result.stdout + result.stderr)
    return errors


def add_ignores(path: Path, codes_by_line: dict[int, set[str]]) -> None:
    text = path.read_text()
    lines = text.splitlines()
    comments: dict[int, int] = {}
    # Lines that end inside a multi-line string, where a comment can't go.
    in_string: set[int] = set()
    for token in tokenize.generate_tokens(io.StringIO(text).readline):
        if token.type == tokenize.COMMENT:
            comments[token.start[0]] = token.start[1]
        else:
            in_string.update(range(token.start[0], token.end[0]))
    for number, codes in codes_by_line.items():
        line = lines[number - 1]
        if number in in_string or line.endswith("\\"):
            # shortcut: no such error so far, drop the snippet from the page when one shows up.
            raise SystemExit(f"Cannot place an ignore comment on {path}:{number}")
        ignore = f"# type: ignore[{', '.join(sorted(codes))}]"
        # A `type: ignore` only counts as the first comment of its line.
        column = comments.get(number, len(line))
        lines[number - 1] = f"{line[:column].rstrip()}  {ignore}  {line[column:]}".rstrip()
    path.write_text("\n".join(lines) + "\n")


def generate(source: Path, version: str) -> None:
    stats: Counter[str] = Counter()
    for old in OUT.iterdir():
        if old.is_dir():
            shutil.rmtree(old)
    shutil.copy(source / "LICENSE", OUT / "LICENSE")
    docs = source / "docs"
    for page in sorted(docs.rglob("*.txt")):
        rel = page.relative_to(docs)
        if rel.parts[0] in SKIPPED_SECTIONS:
            continue
        snippets = parse_page(page.read_text(), stats)
        if snippets:
            name = re.sub(r"\W", "_", str(rel.with_suffix("")))
            url = f"https://github.com/django/django/blob/{version}/docs/{rel}"
            write_page(name, snippets, url, version, stats)

    # An ignored error can't hide another one, but a second run proves the result is clean.
    for attempt in range(2):
        errors = mypy_errors()
        if not errors:
            break
        if attempt:
            raise SystemExit(f"mypy still reports errors after adding ignores: {dict(errors)}")
        for path, codes_by_line in errors.items():
            add_ignores(path, codes_by_line)
            stats["ignored errors"] += sum(map(len, codes_by_line.values()))
            for codes in codes_by_line.values():
                stats.update(f"  [{code}]" for code in codes)
    for label, count in stats.items():
        print(f"{count:6} {label}")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--django", type=Path, help="a Django checkout, instead of fetching the installed version")
    args = parser.parse_args()
    version = django.__version__
    with tempfile.TemporaryDirectory() as tmp:
        source: Path = args.django or Path(tmp)
        if not args.django:
            clone = ["git", "clone", "--quiet", "--depth=1", f"--branch={version}", "--filter=blob:none", "--sparse"]
            subprocess.run([*clone, "https://github.com/django/django", tmp], check=True)
            subprocess.run(["git", "-C", tmp, "sparse-checkout", "set", "docs"], check=True)
        generate(source, version)


if __name__ == "__main__":
    main()
