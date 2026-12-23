"""One-command local launcher for the Singhal Clinic website."""

from pathlib import Path
import subprocess
import sys


PROJECT_DIR = Path(__file__).resolve().parent
VENV_DIR = PROJECT_DIR / ".venv"
VENV_PYTHON = VENV_DIR / "Scripts" / "python.exe"
REQUIREMENTS = PROJECT_DIR / "requirements.txt"


def run_setup_command(command: list[str], label: str) -> None:
    print(label, flush=True)
    try:
        subprocess.run(command, cwd=PROJECT_DIR, check=True)
    except subprocess.CalledProcessError as error:
        raise SystemExit(
            f"Setup could not finish (exit code {error.returncode}). "
            "Check your internet connection and run main.py again."
        ) from error


def start_server() -> None:
    if not VENV_PYTHON.exists():
        run_setup_command(
            [sys.executable, "-m", "venv", str(VENV_DIR)],
            "Preparing the website's local Python environment...",
        )

    has_flask = subprocess.run(
        [str(VENV_PYTHON), "-c", "import flask"],
        cwd=PROJECT_DIR,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
        check=False,
    ).returncode == 0

    if not has_flask:
        run_setup_command(
            [str(VENV_PYTHON), "-m", "pip", "install", "-r", str(REQUIREMENTS)],
            "Installing Flask once for this website...",
        )

    if Path(sys.executable).resolve() != VENV_PYTHON.resolve():
        result = subprocess.run(
            [str(VENV_PYTHON), str(Path(__file__).resolve()), "--serve"],
            cwd=PROJECT_DIR,
            check=False,
        )
        raise SystemExit(result.returncode)

    from app import app

    print("\nSinghal Clinic website is ready:", flush=True)
    print("http://127.0.0.1:5000\n", flush=True)
    print("Keep this window open while using the site. Press Ctrl+C to stop it.\n", flush=True)
    app.run(host="127.0.0.1", port=5000, debug=True, use_reloader=False)


if __name__ == "__main__":
    start_server()
