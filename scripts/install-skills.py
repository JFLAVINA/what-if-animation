"""Install the What-If skill and its companion skills from a local checkout."""
import argparse
import os
from pathlib import Path
import shutil


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--skills-dir", type=Path, default=Path(os.environ.get("CODEX_HOME", Path.home() / ".codex")) / "skills")
    args = parser.parse_args()
    root = Path(__file__).resolve().parents[1]
    destination = args.skills_dir.expanduser().resolve()
    packages = [root] + sorted(p for p in (root / "skills").iterdir() if (p / "SKILL.md").is_file())
    destination.mkdir(parents=True, exist_ok=True)
    for source in packages:
        name = "what-if-animation" if source == root else source.name
        target = destination / name
        if target.exists():
            print(f"Skipped existing {target}")
            continue
        if source == root:
            target.mkdir()
            for filename in ("SKILL.md", "AGENTS.md"):
                shutil.copy2(root / filename, target / filename)
            for directory in ("agents", "references", "scripts", "skills"):
                shutil.copytree(root / directory, target / directory, ignore=shutil.ignore_patterns("__pycache__", "*.pyc", ".git", ".env*", ".venv"))
        else:
            shutil.copytree(source, target, ignore=shutil.ignore_patterns("__pycache__", "*.pyc", ".git", ".env*"))
        print(f"Installed {target}")
    print("Restart Codex to discover newly installed skills.")


if __name__ == "__main__":
    main()
