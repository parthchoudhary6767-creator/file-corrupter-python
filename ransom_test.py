from pathlib import Path
from datetime import datetime

TEST_DIR = Path("testing_folder")
BACKUP_DIR = TEST_DIR / "backups"
MARKER = "\n[INFECTION SIMULATION MARKER]\n"


def setup():
    TEST_DIR.mkdir(exist_ok=True)
    BACKUP_DIR.mkdir(exist_ok=True)


def simulate_infection(file_path):
    if not file_path.is_file():
        return "Skipped: not a file"

    if file_path.suffix == ".py":
        return "Skipped: Python scripts are excluded"

    content = file_path.read_text(errors="replace")

    if MARKER.strip() in content:
        return "Already simulated"

    backup = BACKUP_DIR / f"{file_path.name}.backup"
    backup.write_text(content)

    file_path.write_text(content + MARKER)

    return "Modified (simulation)"


def main():
    setup()

    files = [
        f for f in TEST_DIR.iterdir()
        if f.is_file() and f.parent != BACKUP_DIR
    ]

    if not files:
        print(f"Place test files in: {TEST_DIR.resolve()}")
        return

    for file_path in files:
        result = simulate_infection(file_path)
        print(f"{file_path.name}: {result}")

    print("\nSimulation complete. Backups are stored in testing_folder/backups.")


if __name__ == "__main__":
    main()