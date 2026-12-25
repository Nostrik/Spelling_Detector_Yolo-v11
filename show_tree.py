from pathlib import Path

ROOT = Path(__file__).parent
IGNORE = {".venv", "__pycache__", ".git"}


def show_tree(path: Path, prefix: str = ""):
    items = sorted(
        (p for p in path.iterdir() if p.name not in IGNORE),
        key=lambda p: (p.is_file(), p.name.lower())
    )

    for index, item in enumerate(items):
        last = index == len(items) - 1
        print(prefix + ("└── " if last else "├── ") + item.name)

        if item.is_dir():
            show_tree(item, prefix + ("    " if last else "│   "))


print(ROOT.name)
show_tree(ROOT)
