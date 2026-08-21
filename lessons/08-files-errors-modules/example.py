from pathlib import Path

path = Path("notes.txt")
try:
    path.write_text("Learn Python every day!", encoding="utf-8")
    print(path.read_text(encoding="utf-8"))
except OSError as error:
    print(f"File error: {error}")
