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


def check(root):
    problems = []
    rooms = defaultdict(set)
    short_names = Counter()
    for path in inventory(root):
        source = (root / path).read_text(encoding="utf-8-sig", errors="replace")
        if path.suffix == ".md":
            for target in re.findall(r"\]\(([^:#)\s]+)(?:#[^)]*)?\)", source):
                if not target.endswith((".omg", ".md")):
                    continue
                local = (root / path.parent / unquote(target)).resolve()
                if local.is_relative_to(root) and not local.is_file():
                    problems.append(f"{path} links to missing {target}")
            continue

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
    raise SystemExit(int(sum(check(root.resolve()) for root in options.roots) > 0))
