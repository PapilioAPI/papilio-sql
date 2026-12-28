import sys
from collections.abc import Generator
from importlib.util import find_spec
from pathlib import Path
from types import ModuleType

from papilio_helpers import discovery

type DiscoverySource = str | Path | ModuleType


def _module_name(relative: Path) -> str | None:
    parts = relative.with_suffix("").parts
    if parts and parts[-1] == "__init__":
        parts = parts[:-1]
    if parts and all(part.isidentifier() for part in parts):
        return ".".join(parts)
    return None


def _python_files(directory: Path, filename: str | None = None) -> Generator[Path]:
    files = (
        discovery.from_path(directory)
        if filename is None
        else discovery.find_named(directory, filename=filename)
    )
    for file in files:
        if file.suffix != ".py":
            continue
        yield file


def from_file(file: str | Path, *, base: str | Path = ".") -> list[str]:
    """Select one Python module by file path relative to an import root."""
    source = Path(file).resolve(strict=True)
    root = Path(base).resolve()
    relative = source.relative_to(root)
    name = _module_name(relative)
    if source.suffix != ".py" or not source.is_file() or name is None:
        raise ValueError(f"Expected a Python module file: {source}")
    return [name]


def _from_directory(
    path: str | Path, filename: str | None, base: str | Path
) -> list[str]:
    directory = Path(path).resolve(strict=True)
    if not directory.is_dir():
        raise NotADirectoryError(directory)
    root = Path(base).resolve()
    directory.relative_to(root)
    paths = (file.relative_to(root) for file in _python_files(directory, filename))
    return [name for path in paths if (name := _module_name(path)) is not None]


def from_path(path: str | Path | ModuleType, *, base: str | Path = ".") -> list[str]:
    """Select Python modules under a package or directory recursively."""
    if isinstance(path, ModuleType):
        return discovery.from_path(path)
    return _from_directory(path, None, base)


def find_files(path: str | Path, *, filename: str, base: str | Path = ".") -> list[str]:
    """Select only modules with the given Python filename under a directory."""
    file = Path(filename)
    if file.name != filename or file.suffix != ".py" or not file.stem.isidentifier():
        raise ValueError(f"Expected a Python filename such as db.py: {filename!r}")
    return _from_directory(path, filename, base)


def handle(*selections: list[str] | tuple[str, ...]) -> list[ModuleType]:
    """Import selected module names once, in selection order."""
    names = [name for selection in selections for name in selection]
    return discovery.load_modules(*names)


def _import_file(file: Path, roots: tuple[Path, ...]) -> ModuleType:
    file = file.resolve()
    for directory in roots:
        if not file.is_relative_to(directory):
            continue
        relative = file.relative_to(directory)
        name = _module_name(relative)
        if name is None:
            continue
        try:
            spec = find_spec(name)
        except ModuleNotFoundError as error:
            if error.name and (name == error.name or name.startswith(f"{error.name}.")):
                continue
            raise
        if spec is not None and spec.origin and Path(spec.origin).resolve() == file:
            return discovery.load_module(name)
    raise ImportError(f"Discovery source {file} must be on the Python import path.")


def _path_modules(source: Path) -> Generator[ModuleType]:
    source = source.resolve(strict=True)
    # Import roots are shared by all files in this discovery run.
    roots = tuple(Path(root).resolve() for root in sys.path)
    if source.is_dir():
        for file in _python_files(source):
            relative = file.relative_to(source)
            if all(part.isidentifier() for part in relative.with_suffix("").parts):
                yield _import_file(file, roots)
    elif source.suffix == ".py":
        yield _import_file(source, roots)
    else:
        raise ValueError(f"Expected a Python file or directory: {source}")


def discover_modules(*sources: DiscoverySource) -> Generator[ModuleType]:
    """Import the specified modules, packages, Python files or directories."""
    seen: set[str] = set()
    for source in sources:
        if isinstance(source, ModuleType):
            modules = iter((source,))
        elif isinstance(source, Path):
            modules = _path_modules(source)
        elif not source.strip():
            raise ValueError(
                "A discovery source must name a module, file or directory."
            )
        elif "/" in source or "\\" in source or source.endswith(".py"):
            path = Path(source)
            modules = _path_modules(path)
        else:
            root = discovery.load_module(source)
            names = discovery.from_path(root)
            modules = map(discovery.load_module, names)
        for module in modules:
            if module.__name__ not in seen:
                seen.add(module.__name__)
                yield module
