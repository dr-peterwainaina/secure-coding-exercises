# Intentionally vulnerable. For teaching only.
from pathlib import Path


def resolve(base, name):
    return Path(base) / name
