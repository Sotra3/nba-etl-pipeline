import os
from pathlib import Path
from dotenv import load_dotenv

PROJECT_ROOT = Path(__file__).resolve().parent.parent
load_dotenv(PROJECT_ROOT / ".env")

REQUIRED_DATA_FILES = (
    "team.csv",
    "game.csv",
    "player.csv",
    "common_player_info.csv",
)

EXAMPLE_DATA_DIR = PROJECT_ROOT / "examples" / "data"
configured_data_dir = os.getenv("NBA_DATA_DIR")

if configured_data_dir:
    configured_path = Path(configured_data_dir)
    DATA_DIR = (
        configured_path
        if configured_path.is_absolute()
        else PROJECT_ROOT / configured_path
    )
else:
    FULL_DATA_DIR = PROJECT_ROOT / "data"
    present_files = [
        (FULL_DATA_DIR / filename).is_file()
        for filename in REQUIRED_DATA_FILES
    ]

    if all(present_files):
        DATA_DIR = FULL_DATA_DIR
    elif any(present_files):
        missing_files = [
            filename
            for filename, present in zip(REQUIRED_DATA_FILES, present_files)
            if not present
        ]
        raise FileNotFoundError(
            f"Incomplete full dataset in {FULL_DATA_DIR}. "
            f"Missing files: {', '.join(missing_files)}"
        )
    else:
        DATA_DIR = EXAMPLE_DATA_DIR