#!/usr/bin/env python3
"""Import a generated SDK zip into this repo.

    python scripts/import_sdk.py path/to/<sdk>.zip

Generated paths are replaced; ours are untouched; preserved files (pyproject.toml,
README.md, LICENSE, SECURITY.md) are created once, then only diffed. The generated import
package is renamed to arina_grid_di when the generator was configured with another project
name; the version in pyproject.toml is written back into the generated _version.py; environment variable names
are rewritten to the ARINA_GRID_* family and the distribution name in shipped docs to the
one in pyproject.toml (the generator derives both from the API title and offers no setting);
the placeholder default base URL the generator emits when no environment is configured
is replaced by an error (a client must never fall back to a host we do not own); and multipart
file arrays are sent as repeated bare field names (``files``), which is what the API reads,
instead of the generator's default ``files[]``; and a question to a repository waits up to ten
minutes for its answer instead of one.
See CONTRIBUTING.md.
"""

from __future__ import annotations

import difflib
import re
import shutil
import sys
import tempfile
import zipfile
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
PACKAGE = REPO / "src" / "arina_grid_di"
PYPROJECT = REPO / "pyproject.toml"

# Zip-owned paths, replaced wholesale (minus OURS_INSIDE_GENERATED).
GENERATED = [
    "src/arina_grid_di",
    "api.md",
    "SKILL.md",
    ".claude",
    ".manifest.json",
    "tests/smoke_support.py",
    "tests/api_resources",
    ".gitignore",
]

# Hand-written code living under a generated directory.
OURS_INSIDE_GENERATED = [
    "src/arina_grid_di/lib",
]

# Created on first import, then owned here; diffed on later imports.
PRESERVED = [
    "pyproject.toml",
    "README.md",
    "LICENSE",
    "SECURITY.md",
]

VERSION_RE = re.compile(r'^(version\s*=\s*)"([^"]+)"', re.MULTILINE)
# Keeps the trailing `# x-release-please-version` marker: release-please bumps the line by it.
VERSION_PY_RE = re.compile(r'^(__version__\s*=\s*)"([^"]+)"', re.MULTILINE)


def fail(message: str) -> None:
    print(f"error: {message}", file=sys.stderr)
    raise SystemExit(1)


def extract(zip_path: Path, into: Path) -> tuple[Path, str]:
    """Unzip; return the directory that holds pyproject.toml and the generated package's name."""
    with zipfile.ZipFile(zip_path) as archive:
        archive.extractall(into)
    candidates = [p.parent for p in into.rglob("pyproject.toml")]
    if len(candidates) != 1:
        fail(f"expected exactly one pyproject.toml in the zip, found {len(candidates)}")
    root = candidates[0]
    clients = list(root.glob("src/*/_client.py"))
    if len(clients) != 1:
        fail(f"expected exactly one src/<package>/_client.py in the zip, found {len(clients)}")
    return root, clients[0].parent.name


def rename_import_package(source: Path, theirs: str) -> str:
    """Give the extracted zip our import name before anything is copied into the repo.

    The generator derives the package directory from the project name it was configured with
    and offers no separate setting; a zip from a project without that name arrives as
    ``arina_document_intelligence``. Renaming the extracted copy keeps the generated/ours split
    intact, and a zip that already uses our name makes this a no-op.
    """
    ours = PACKAGE.name
    if theirs == ours:
        return f"generated package already named {ours}"
    (source / "src" / theirs).rename(source / "src" / ours)
    pattern = re.compile(rf"(?<![A-Za-z0-9_]){re.escape(theirs)}(?![A-Za-z0-9_])")
    count = 0
    for path in (p for p in source.rglob("*") if p.is_file()):
        try:
            text = path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            continue
        text, n = pattern.subn(ours, text)
        if n:
            path.write_text(text, encoding="utf-8")
            count += n
    return f"generated package renamed {theirs} -> {ours} ({count} mentions)"


def replace_generated(source: Path) -> list[str]:
    """Copy generated paths from ``source`` into the repo. Returns what was replaced."""
    replaced: list[str] = []
    keep = [REPO / p for p in OURS_INSIDE_GENERATED]

    for rel in GENERATED:
        src, dst = source / rel, REPO / rel
        if not src.exists():
            print(f"note: zip has no {rel}; leaving ours in place")
            continue
        if src.is_dir():
            if dst.exists():
                for child in dst.iterdir():
                    if any(child == k or k.is_relative_to(child) for k in keep):
                        # Contains (or is) one of ours: descend instead of deleting.
                        _remove_generated_within(child, keep)
                    else:
                        shutil.rmtree(child) if child.is_dir() else child.unlink()
            shutil.copytree(src, dst, dirs_exist_ok=True)
        else:
            dst.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(src, dst)
        replaced.append(rel)
    return replaced


def _remove_generated_within(directory: Path, keep: list[Path]) -> None:
    """Delete everything under ``directory`` except the ``keep`` paths."""
    if directory in keep:
        return
    if directory.is_file():
        directory.unlink()
        return
    for child in directory.iterdir():
        if any(child == k or k.is_relative_to(child) for k in keep):
            _remove_generated_within(child, keep)
        else:
            shutil.rmtree(child) if child.is_dir() else child.unlink()


def handle_preserved(source: Path) -> tuple[list[str], list[str]]:
    """Bootstrap missing preserved files; diff the rest. Returns (created, differing)."""
    created: list[str] = []
    differing: list[str] = []
    for rel in PRESERVED:
        src, dst = source / rel, REPO / rel
        if not src.exists():
            continue
        if not dst.exists():
            shutil.copy2(src, dst)
            created.append(rel)
            continue
        theirs = src.read_text(encoding="utf-8").splitlines(keepends=True)
        ours = dst.read_text(encoding="utf-8").splitlines(keepends=True)
        if theirs != ours:
            differing.append(rel)
            print(f"\n--- {rel}: generated version differs from ours (ours is kept) ---")
            sys.stdout.writelines(difflib.unified_diff(ours, theirs, fromfile=f"ours/{rel}", tofile=f"zip/{rel}", n=1))
    return created, differing


def restore_version() -> str:
    """Write the version from pyproject.toml into the generated _version.py."""
    pyproject = (REPO / "pyproject.toml").read_text(encoding="utf-8")
    match = VERSION_RE.search(pyproject)
    if not match:
        fail("could not find a version line in pyproject.toml")
    version = match.group(2)
    version_py = PACKAGE / "_version.py"
    text = version_py.read_text(encoding="utf-8")
    new_text, count = VERSION_PY_RE.subn(rf'\g<1>"{version}"', text)
    if count != 1:
        fail("could not find __version__ in the generated _version.py")
    version_py.write_text(new_text, encoding="utf-8")
    return version


# Generated env var name -> ours. A key that is absent is treated as already renamed, so this
# step retires itself if the generator adopts the names.
ENV_RENAMES = {
    "API_KEY": "ARINA_GRID_API_KEY",
    "ARINA_BASE_URL": "ARINA_GRID_BASE_URL",
    "ARINA_LOG": "ARINA_GRID_LOG",
    "ARINA_CUSTOM_HEADERS": "ARINA_GRID_CUSTOM_HEADERS",
}
RENAME_FILES = [
    "src/arina_grid_di/**/*.py",
    "api.md",
    "SKILL.md",
    ".claude/**/*.md",
    "tests/smoke_support.py",
    "tests/api_resources/**/*.py",
]
PROJECT_NAME_RE = re.compile(r'^name\s*=\s*"([^"]+)"', re.MULTILINE)

PLACEHOLDER_BASE_URL = re.compile(
    r'(if base_url is None:\n(?P<indent>\s+)base_url = os\.environ\.get\("(?P<env>[A-Z0-9_]+)"\)\n'
    r'\s+if base_url is None:\n\s+)base_url = "https://example\.com"'
)


def _generated_text_files():
    for pattern in RENAME_FILES:
        for path in REPO.glob(pattern):
            if path.is_file() and "lib" not in path.relative_to(REPO).parts:
                yield path


def rename_package(source: Path) -> str:
    """Make shipped docs name our distribution, whatever name the generator was configured with."""
    theirs = PROJECT_NAME_RE.search((source / "pyproject.toml").read_text(encoding="utf-8"))
    ours = PROJECT_NAME_RE.search(PYPROJECT.read_text(encoding="utf-8"))
    if not theirs or not ours or theirs.group(1) == ours.group(1):
        return f"generated docs already name {ours.group(1) if ours else '?'}"
    count = 0
    for path in _generated_text_files():
        text = path.read_text(encoding="utf-8")
        if theirs.group(1) in text:
            count += text.count(theirs.group(1))
            path.write_text(text.replace(theirs.group(1), ours.group(1)), encoding="utf-8")
    return f"generated docs renamed {theirs.group(1)} -> {ours.group(1)} ({count} mentions)"


def rename_env_vars() -> str:
    """Rewrite generated environment variable names to the ARINA_GRID_* family."""
    counts = dict.fromkeys(ENV_RENAMES, 0)
    for path in _generated_text_files():
        text = original = path.read_text(encoding="utf-8")
        for old, new in ENV_RENAMES.items():
            text, n = re.subn(rf"(?<![A-Za-z0-9_]){old}(?![A-Za-z0-9_])", new, text)
            counts[old] += n
        if text != original:
            path.write_text(text, encoding="utf-8")
    if not counts["API_KEY"] and not counts["ARINA_BASE_URL"]:
        return "generated code already uses ARINA_GRID_* names; nothing renamed"
    return "env vars renamed: " + ", ".join(f"{k}->{v} ({counts[k]})" for k, v in ENV_RENAMES.items())


def patch_placeholder_base_url() -> str:
    """Make base_url required when the generator emitted its placeholder default.

    With no environment configured, generated clients fall back to https://example.com and
    would send the API key there. Replace that fallback with the SDK's own error. Once a
    production environment is configured the placeholder is gone and this is a no-op.
    """
    client_py = PACKAGE / "_client.py"
    text = client_py.read_text(encoding="utf-8")
    error = re.search(r"raise (\w+Error)\(", text)
    if not error:
        fail("_client.py: could not find the SDK error class")

    def replacement(match: re.Match) -> str:
        indent, env = match["indent"], match["env"]
        return (
            f"{match.group(1)}raise {error.group(1)}(\n"
            f'{indent}    "The base_url client option must be set either by passing base_url to the client '
            f'or by setting the {env} environment variable"\n'
            f"{indent})"
        )

    text, count = PLACEHOLDER_BASE_URL.subn(replacement, text)
    if count == 0:
        return "generated client has a real default base URL; no patch needed"
    if count != 2:
        fail(f"_client.py: expected the placeholder in both sync and async clients, patched {count}")
    client_py.write_text(text, encoding="utf-8")
    return "placeholder default base URL replaced with a required-option error (sync + async)"


# One call per line: `extract_files(cast(...), paths=[["files", "<array>"]])`, not yet given a format.
MULTIPART_ARRAY_RE = re.compile(r'extract_files\((?P<args>.*?paths=\[\[[^\]]*"<array>"[^\]]*\]\])\)')


PYTHON_FLOOR_RE = re.compile(r'^requires-python\s*=\s*">=\s*(\d+\.\d+)"', re.MULTILINE)
DOCS_FLOOR_RE = re.compile(r"Python (\d+\.\d+) or newer")


def rename_python_floor() -> str:
    """Make shipped docs state the floor in pyproject's requires-python, not the generator's default."""
    match = PYTHON_FLOOR_RE.search(PYPROJECT.read_text(encoding="utf-8"))
    if not match:
        return "no requires-python floor in pyproject.toml; docs left alone"
    floor = match.group(1)
    count = 0
    for path in _generated_text_files():
        text = path.read_text(encoding="utf-8")
        new_text, n = DOCS_FLOOR_RE.subn(f"Python {floor} or newer", text)
        if new_text != text:
            path.write_text(new_text, encoding="utf-8")
            count += n
    if not count:
        return f"shipped docs already state Python {floor} or newer"
    return f"shipped docs rewritten to Python {floor} or newer ({count})"


def patch_multipart_arrays() -> str:
    """Send multipart file arrays as repeated ``files`` parts, the form the API reads.

    The generated runtime can emit array parts four ways and the resource methods leave it at
    the default, ``files[]``; the API (FastAPI) only reads repeated bare names and answers 422
    to the bracketed form. Pass ``array_format="repeat"`` at every ``<array>`` extraction. If the
    generator starts passing a format itself this finds nothing and does nothing.
    """
    patched = 0
    already = 0
    for path in (PACKAGE / "resources").rglob("*.py"):
        text = path.read_text(encoding="utf-8")
        already += text.count('"<array>"]], array_format=')

        def replacement(match: re.Match) -> str:
            return f'extract_files({match["args"]}, array_format="repeat")'

        new_text, count = MULTIPART_ARRAY_RE.subn(replacement, text)
        if count:
            path.write_text(new_text, encoding="utf-8")
            patched += count
    if patched:
        return f"multipart file arrays sent as repeated bare parts ({patched} call sites)"
    if already:
        return f"generated code already names its {already} multipart array parts; no patch needed"
    return "no multipart file arrays in the generated code; no patch needed"


ASK_OPTIONS_RE = re.compile(
    r"(?P<indent> +)timeout=timeout,\n(?= +max_retries=max_retries\n +if is_given\(max_retries\)\n +else \(not_given)"
)
ASK_IMPORT = "from ..._base_client import make_request_options\n"


def patch_ask_timeout() -> str:
    """Let a question wait up to ten minutes: an answer from the agent can take several.

    The API document has no way to say so, and the client's default is one minute. A timeout
    given to the client or to the call still wins. The two ask methods are the ones that are
    not sent again by default, which is how they are found here.
    """
    path = PACKAGE / "resources" / "repositories" / "repositories.py"
    text = path.read_text(encoding="utf-8")

    def replacement(match: re.Match) -> str:
        indent = match["indent"]
        return (
            f"{indent}timeout=ASK_TIMEOUT\n"
            f"{indent}if not is_given(timeout) and self._client.timeout == DEFAULT_TIMEOUT\n"
            f"{indent}else timeout,\n"
        )

    text, count = ASK_OPTIONS_RE.subn(replacement, text)
    if count != 4 or text.count(ASK_IMPORT) != 1:
        fail(f"repositories.py: expected ask and ask_stream in both clients, patched {count}")
    text = text.replace(ASK_IMPORT, f"{ASK_IMPORT}from ..._constants import DEFAULT_TIMEOUT\n")
    text = text.replace(
        "\n\nclass RepositoriesResource(",
        "\nASK_TIMEOUT = httpx.Timeout(600, connect=5.0)\n\n\nclass RepositoriesResource(",
        1,
    )
    path.write_text(text, encoding="utf-8")
    return "ask and ask_stream wait up to 600 s (sync + async)"


def main(argv: list[str]) -> int:
    if len(argv) != 2:
        print(__doc__)
        return 2
    zip_path = Path(argv[1]).expanduser().resolve()
    if not zip_path.is_file():
        fail(f"no such file: {zip_path}")

    with tempfile.TemporaryDirectory() as tmp:
        source, their_package = extract(zip_path, Path(tmp))
        import_name = rename_import_package(source, their_package)
        replaced = replace_generated(source)
        created, differing = handle_preserved(source)
        package = rename_package(source)

    version = restore_version()
    renamed = rename_env_vars()
    patched = patch_placeholder_base_url()
    floor = rename_python_floor()
    arrays = patch_multipart_arrays()
    ask = patch_ask_timeout()

    print("\nimport complete")
    print(f"  replaced (generated): {', '.join(replaced)}")
    if created:
        print(f"  created (preserved, first import): {', '.join(created)}")
    if differing:
        print(f"  review (preserved, zip differs): {', '.join(differing)}")
    print(f"  version restored to {version} in _version.py")
    print(f"  package:  {package}")
    print(f"  import:   {import_name}")
    print(f"  env vars: {renamed}")
    print(f"  base url: {patched}")
    print(f"  floor:    {floor}")
    print(f"  arrays:   {arrays}")
    print(f"  ask:      {ask}")
    print("\nnext: pytest, then commit as feat:/fix: describing the API change.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
