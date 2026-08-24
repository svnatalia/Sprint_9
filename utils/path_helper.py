from pathlib import Path

# Определяем корень проекта относительно данного файла
BASE_DIR = Path(__file__).resolve().parent.parent

def get_asset_path(filename: str) -> str:
    # Возвращаем абсолютный путь к файлу в директории assets
    path = BASE_DIR / "assets" / filename
    if not path.exists():
        raise FileNotFoundError(f"Файл {filename} не найден в директории assets: {path}")
    return str(path)