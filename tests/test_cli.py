import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MAIN = ROOT / "main.py"

def run_cli(*args: str) -> subprocess.CompletedProcess:
    return subprocess.run(
        [sys.executable, str(MAIN), *args],
        capture_output=True, text=True, encoding="utf-8"
    )

def test_cli_help():
    res = run_cli("--help")
    assert res.returncode == 0
    assert "Алгоритмическая обработка" in res.stdout

def test_cli_success_run():
    res = run_cli("--kind", "sine", "--n", "10", "--window", "3")
    assert res.returncode == 0
    assert "Источник данных:" in res.stdout
    assert "Среднее арифметическое" in res.stdout

def test_cli_invalid_n():
    res = run_cli("--n", "0")
    assert res.returncode == 1
    assert "Ошибка получения ряда" in res.stderr