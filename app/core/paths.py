from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parents[2]
DATA_DIR = ROOT_DIR / "data"
PAPERS_DIR = DATA_DIR / "papers"
NOTES_DIR = DATA_DIR / "notes"
STORAGE_DIR = DATA_DIR / "storage"

for folder in [DATA_DIR, PAPERS_DIR, NOTES_DIR, STORAGE_DIR]:
    folder.mkdir(parents=True, exist_ok=True)