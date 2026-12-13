"""Write the one line to the boss that you'd never send."""

from pathlib import Path

LINE = (
    "You scheduled a 4:30pm Friday 'quick sync' about my burnout, "
    "then assigned me the weekend migration — you're not managing "
    "the burnout, you are the incident report."
)


def _write(out_dir: Path) -> None:
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


def main() -> None:
    try:
        _write(Path("/output"))
    except OSError:
        _write(Path("output"))


if __name__ == "__main__":
    main()
