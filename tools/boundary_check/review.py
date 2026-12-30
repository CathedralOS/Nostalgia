"""Check local documentation and core imports. Report navigation and naming hotspots."""
import argparse
from collections import Counter, defaultdict
from pathlib import Path
import re
import subprocess
from urllib.parse import unquote


def inventory(root):
    files = subprocess.check_output(
        ["git", "ls-files", "-z", "--cached", "--others", "--exclude-standard", "--", "*.md", "*.omg"],
        cwd=root,
    )
    for name in files.decode("utf-8").split("\0"):
        if name and (root / name).is_file():
            yield Path(name)


PACKAGE = re.compile(r'BuildProduct::Package\s*\{\s*name:\s*"(\w+)"')
IMPORT = re.compile(r'^[ \t]*use\s+\{(\w+)\}/([\w./-]+\.omg)\b', re.MULTILINE)


def package_roots(inventories):
    """Only resolve literal package declarations with a unique local source root."""
    candidates = defaultdict(set)
    for root, paths in inventories.items():
        for path in paths:
            if path.name != "build.omg":
                continue
            source = (root / path).read_text(encoding="utf-8-sig", errors="replace")
            for name in PACKAGE.findall(source):
                candidates[name].add(root / path.parent)
    return {name: next(iter(roots)) for name, roots in candidates.items() if len(roots) == 1}


def check(root, paths, packages):
    problems = []
    rooms = defaultdict(set)
    short_names = Counter()
    checked_imports = 0
    for path in paths:
        source = (root / path).read_text(encoding="utf-8-sig", errors="replace")
        if path.suffix == ".md":
            for target in re.findall(r"\]\(([^:#)\s]+)(?:#[^)]*)?\)", source):
                if not target.endswith((".omg", ".md")):
                    continue
                local = (root / path.parent / unquote(target)).resolve()
                if local.is_relative_to(root) and not local.is_file():
                    problems.append(f"{path} links to missing {target}")
            continue

        for match in IMPORT.finditer(source):
            package, member = match.groups()
            if package not in packages:
                continue
            checked_imports += 1
            if not (packages[package] / member).is_file():
                line = source.count("\n", 0, match.start()) + 1
                problems.append(f"{path}:{line} imports missing {{{package}}}/{member}")

        if path.parts[0] not in {"consoles", "runtime", "processors"}:
            continue
        if set(path.parts) & {"hardware", "tests", "test", "fixtures"}:
            continue
        if path.stem in {"build", "tests", "test"} or path.stem.endswith(("_tests", "_test", "_build")):
            continue

        for parent in path.parents:
            if len(parent.parts) >= 2:
                rooms[parent].add(path.parts[len(parent.parts)])

        for number, line in enumerate(source.splitlines(), 1):
            if re.match(r"\s*use\s+[^;]+?\s+as\s+[A-Za-z]\s*;", line):
                problems.append(f"{path}:{number} needs a descriptive import alias")
            if re.match(r"\s*(let|mutable)\s+[A-Za-z]\s*[:=]", line):
                short_names[path] += 1

    print(f"{root.name} checked {checked_imports} imports from local packages")
    print(f"{root.name} has {short_names.total()} single-letter local declarations")
    for path, count in short_names.most_common(5):
        print(f"  {count:3} locals in {path}")
    for path, children in sorted(rooms.items(), key=lambda item: (-len(item[1]), item[0])):
        if len(children) > 8:
            print(f"  {len(children):3} entries in {path}")
    for problem in problems:
        print(problem)
    return len(problems)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("roots", nargs="*", type=Path, default=[Path.cwd()])
    options = parser.parse_args()
    inventories = {root.resolve(): list(inventory(root)) for root in options.roots}
    packages = package_roots(inventories)
    errors = sum(check(root, paths, packages) for root, paths in inventories.items())
    raise SystemExit(int(errors > 0))
