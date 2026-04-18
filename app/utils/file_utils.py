from pathlib import Path


BASE_DIR = Path("generated")


def ensure_generated_dir():
    BASE_DIR.mkdir(parents=True, exist_ok=True)
    return BASE_DIR