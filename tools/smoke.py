"""Render every starter and run the same entrypoint as downstream CI."""

import shutil
import subprocess
import sys
from pathlib import Path
from tempfile import TemporaryDirectory

from copier import run_copy
from tasknest import ToolContext, tool

PROJECT_NAME = "Smoke Test"
HELLO_ONLY = ("tools/hello.py", ".github/workflows/hello.yml")
PACKAGE_ONLY = ("pyproject.toml", "src", "tests", ".github/workflows/test.yml")


def render(source: Path, dest: Path, starter: str) -> None:
    """Render one starter with deterministic answers."""
    run_copy(
        str(source), str(dest),
        data={"project_name": PROJECT_NAME, "starter": starter},
        defaults=True,
    )


def check_paths(dest: Path, present: tuple, absent: tuple) -> None:
    """Assert the expected payload shipped and the other starter did not leak."""
    missing = [p for p in present if not (dest / p).exists()]
    if missing:
        raise ValueError(f"Missing expected files: {missing}")
    leaked = [p for p in absent if (dest / p).exists()]
    if leaked:
        raise ValueError(f"Unexpected files from another starter: {leaked}")
    readme = dest / "README.md"
    if not readme.read_text().startswith(f"# {PROJECT_NAME}\n"):
        raise ValueError("Copier did not render the project name")


def check_workflow(dest: Path, name: str) -> None:
    """Assert the generated project ships exactly one workflow."""
    workflows = list((dest / ".github/workflows").iterdir())
    if [p.name for p in workflows] != [name]:
        raise ValueError(f"Unexpected workflows: {workflows}")


def check_hello(source: Path, tmp: str) -> None:
    """Hello renders alone and prints its greeting."""
    dest = Path(tmp, "hello")
    render(source, dest, "hello")
    check_paths(dest, HELLO_ONLY, PACKAGE_ONLY)
    check_workflow(dest, "hello.yml")
    output = subprocess.check_output([sys.executable, "tools/hello.py"], cwd=dest, text=True)
    if output != "hello world\n":
        raise ValueError(f"Unexpected greeting: {output!r}")
    print(output, end="")


def check_python_package(source: Path, tmp: str) -> None:
    """The package renders alone and its tests pass without installation."""
    dest = Path(tmp, "python-package")
    render(source, dest, "python-package")
    check_paths(dest, PACKAGE_ONLY + ("src/smoke_test/__init__.py",), HELLO_ONLY)
    check_workflow(dest, "test.yml")
    proc = subprocess.run(
        [sys.executable, "-m", "unittest", "discover", "-s", "tests"],
        cwd=dest, capture_output=True, text=True,
    )
    if proc.returncode != 0 or "OK" not in proc.stderr:
        raise ValueError(f"Package tests failed:\n{proc.stderr}")
    print(proc.stderr.strip().splitlines()[-1])


@tool(description="Render each starter and check the generated projects.")
def smoke(ctx: ToolContext) -> None:
    """Render fresh projects and verify payload isolation per starter."""
    with TemporaryDirectory() as tmp:
        # Stage only authoring inputs: exercise uncommitted edits, not the last tag.
        source = Path(tmp, "source")
        shutil.copytree(ctx.repo_root / "templates", source / "templates")
        shutil.copy2(ctx.repo_root / "copier.yml", source)
        check_hello(source, tmp)
        check_python_package(source, tmp)
