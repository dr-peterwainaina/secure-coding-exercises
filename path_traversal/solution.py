from pathlib import Path


def resolve(base, name):
    root = Path(base).resolve()
    target = (root / name).resolve()
    if not target.is_relative_to(root):
        raise ValueError("path escapes base folder")
    return target
