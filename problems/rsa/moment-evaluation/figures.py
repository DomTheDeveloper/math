"""Run the frozen figure source without overwriting the published figures.

Publication helper by Dom the Developer. Outputs go to reproduced-figures/.
"""
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile


def main():
    if len(sys.argv) != 1:
        raise SystemExit("Usage: python figures.py")
    root = Path(__file__).resolve().parent
    with tempfile.TemporaryDirectory(prefix="moment-figure-build-") as temp:
        work = Path(temp)
        shutil.copy2(root / "code/figures.py", work / "figures.py")
        shutil.copy2(root / "data/toy_interval_results.json", work / "toy_interval_results.json")
        subprocess.run([sys.executable, str(work / "figures.py")], cwd=work, check=True)
        output = root / "reproduced-figures"
        output.mkdir(exist_ok=True)
        for image in (work / "figures").iterdir():
            shutil.copy2(image, output / image.name)
        print(f"Reproduced figures: {output}")


if __name__ == "__main__":
    main()
