import os
import sys
from multiprocessing import freeze_support
from pathlib import Path

from fastapi.cli import main as fastapi_main


def main() -> None:
    project_root = Path(__file__).resolve().parents[1]
    app_path = project_root / "src" / "item_organizer" / "main.py"
    port = int(os.getenv("IOR_APP_PORT") or 8097)

    sys.argv = ["fastapi", "dev", "--port", str(port), str(app_path)]
    fastapi_main()


if __name__ == "__main__":
    freeze_support()
    main()
