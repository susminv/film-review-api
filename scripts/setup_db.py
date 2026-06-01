from pathlib import Path
import zipfile
import subprocess

ROOT = Path(__file__).resolve().parent.parent
ZIP_FILE = ROOT / "database" / "dvdrental.zip"
TAR_FILE = ROOT / "database" / "dvdrental.tar"

DB_NAME = "dvdrental"

if not ZIP_FILE.exists():
    raise FileNotFoundError(f"Missing {ZIP_FILE}")

if not TAR_FILE.exists():
    print("Extracting dvdrental.tar...")
    with zipfile.ZipFile(ZIP_FILE, "r") as z:
        z.extractall(TAR_FILE.parent)

print("Creating database...")
subprocess.run(["createdb", DB_NAME], check=False)

print("Restoring database...")
subprocess.run(
    [
        "pg_restore",
        "--clean",
        "--if-exists",
        "-d",
        DB_NAME,
        str(TAR_FILE),
    ],
    check=True,
)

print("Setup complete!")