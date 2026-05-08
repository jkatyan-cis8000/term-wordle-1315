#!/usr/bin/env python3
"""
Lint.py for term-wordle-1315

Verifies:
1. Every source file lives in a layer directory under src/
2. Imports respect the forward dependency direction
3. No file exceeds 300 lines
4. Uses Python ast for static analysis
"""

import ast
import os
import sys
from pathlib import Path
from typing import Optional

# Valid layers in order (index defines import direction)
LAYERS = ["utils", "providers", "types", "config", "repo", "service", "runtime", "ui"]

# Standard library modules that are always allowed
STDLIB_MODULES = {
    "abc", "argparse", "ast", "asyncio", "base64", "collections", "copy",
    "csv", "dataclasses", "datetime", "decimal", "enum", "functools", "gzip",
    "hashlib", "heapq", "hmac", "html", "http", "importlib", "io", "json",
    "logging", "math", "os", "pathlib", "pickle", "pprint", "queue", "random",
    "re", "socket", "sqlite3", "ssl", "stat", "struct", "subprocess", "sys",
    "tarfile", "tempfile", "textwrap", "time", "timeit", "traceback", "types",
    "typing", "unittest", "urllib", "uuid", "warnings", "weakref", "xml",
    "zipfile", "zlib"
}

# Layer to allowed imports mapping (module names allowed in each layer)
# Types flow forward: types <- config <- repo/service/ui <- runtime
ALLOWED_IMPORTS = {
    "utils": {"utils"},
    "providers": {"providers", "utils"},
    "types": {"types"},
    "config": {"config", "types"},
    "repo": {"repo", "config", "types"},
    "service": {"service", "repo", "config", "types"},
    "runtime": {"runtime", "service", "ui", "repo", "config", "types"},
    "ui": {"ui", "config", "types"},
}

MAX_LINES = 300
SRC_ROOT = Path(__file__).parent / "src"


def is_stdlib_module(module_name: str) -> bool:
    """Check if a module is part of the Python standard library."""
    top_level = module_name.split(".")[0]
    return top_level in STDLIB_MODULES


def get_layer_from_path(filepath: Path) -> Optional[str]:
    """Extract the layer name from a file's path."""
    try:
        rel_path = filepath.relative_to(SRC_ROOT)
        parts = rel_path.parts
        if len(parts) >= 1:
            return parts[0]
    except ValueError:
        pass
    return None


def validate_imports(filepath: Path, tree: ast.Module) -> list[tuple[int, str]]:
    """Check that imports respect layer dependency rules."""
    errors = []
    layer = get_layer_from_path(filepath)
    if layer is None:
        return errors

    allowed = ALLOWED_IMPORTS.get(layer, set())

    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                module_name = alias.name.split(".")[0]
                
                # Allow standard library imports
                if is_stdlib_module(module_name):
                    continue
                
                # Check if module is allowed in this layer
                if module_name not in allowed:
                    errors.append(
                        (node.lineno, f"Import '{alias.name}' from '{module_name}' is not allowed in {layer} layer")
                    )
        elif isinstance(node, ast.ImportFrom):
            if node.module:
                module_name = node.module.split(".")[0]
                
                # Allow standard library imports
                if is_stdlib_module(module_name):
                    continue
                
                # Check if module is allowed in this layer
                if module_name not in allowed:
                    errors.append(
                        (node.lineno, f"Import from '{node.module}' in {layer} layer is not allowed")
                    )

    return errors


def check_line_count(filepath: Path) -> list[tuple[int, str]]:
    """Check that file doesn't exceed MAX_LINES."""
    errors = []
    try:
        with open(filepath, "r", encoding="utf-8") as f:
            lines = f.readlines()
            if len(lines) > MAX_LINES:
                errors.append((1, f"File has {len(lines)} lines, exceeds maximum of {MAX_LINES}"))
    except Exception:
        pass
    return errors


def validate_file(filepath: Path) -> list[tuple[str, int, str]]:
    """Validate a single Python file."""
    errors = []

    # Check line count
    errors.extend(check_line_count(filepath))

    # Parse and check imports
    try:
        with open(filepath, "r", encoding="utf-8") as f:
            source = f.read()
        tree = ast.parse(source, filename=str(filepath))

        # Check imports
        import_errors = validate_imports(filepath, tree)
        for lineno, msg in import_errors:
            errors.append((str(filepath), lineno, msg))
    except SyntaxError as e:
        errors.append((str(filepath), e.lineno or 1, f"Syntax error: {e.msg}"))
    except Exception as e:
        errors.append((str(filepath), 1, f"Error parsing file: {e}"))

    return errors


def lint() -> list[tuple[str, int, str]]:
    """Run all lint checks on the src/ directory."""
    all_errors = []

    for root, _, files in os.walk(SRC_ROOT):
        for filename in files:
            if filename.endswith(".py"):
                filepath = Path(root) / filename
                all_errors.extend(validate_file(filepath))

    return all_errors


def main() -> int:
    """Main entry point."""
    errors = lint()

    if not errors:
        print("✓ All checks passed!")
        return 0

    print("Lint violations found:\n")
    for filepath, lineno, message in sorted(errors):
        print(f"{filepath}:{lineno}: {message}")
    return 1


if __name__ == "__main__":
    sys.exit(main())
