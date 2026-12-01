#!/usr/bin/env python3
"""Copy the portable skill into a project without overwriting existing skills."""
import argparse
from pathlib import Path
import shutil

TARGETS = {
    "codex": ".agents/skills",
    "claude": ".claude/skills",
    "cursor": ".cursor/skills",
    "copilot": ".github/skills",
    "gemini": ".gemini/skills",
    "windsurf": ".windsurf/skills",
    "cline": ".cline/skills",
    "opencode": ".opencode/skills",
}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--agent", choices=TARGETS)
    parser.add_argument("--project", type=Path, default=Path.cwd())
    parser.add_argument("--skills-dir", type=Path, help="Explicit destination skills directory for another agent")
    args = parser.parse_args()
    if bool(args.agent) == bool(args.skills_dir):
        parser.error("choose exactly one of --agent or --skills-dir")
    source = Path(__file__).resolve().parent
    base = args.skills_dir if args.skills_dir else args.project / TARGETS[args.agent]
    destination = base.resolve() / "rugui-content"
    if destination.exists():
        parser.exit(1, f"Refusing to overwrite existing skill: {destination}\n")
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.mkdir()
    for name in ("SKILL.md", "editorial-workflow.md", "brand-profile.md", "video-brief.md", "video-workflow.md", "video-review.md"):
        shutil.copy2(source / name, destination / name)
    print(f"Installed {destination}")


if __name__ == "__main__":
    main()
