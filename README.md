# Rugui Agent POC

A shared, portable agent skill for content creation: planning, drafting, editing, and adapting articles, newsletters, social posts, and video scripts.

## Portability contract

The canonical skill is `SKILL.md`, with simple `name` and `description` YAML frontmatter and relative Markdown references. The content workflow requires no proprietary tools, model, runtime, API key, or network access. Research and media generation use the capabilities available in the host agent and expose limitations when unavailable.

This is an initial compatibility scaffold, not a claim of end-to-end certification for every coding agent or version. Automatic discovery varies by product, version, and settings. The current documentation could not be retrieved during setup; the conventional installation paths below must be checked against the version you use. No live agent integration has been tested yet.

## Install into a project

Clone or download this repository, then run (Python 3 required only for this helper):

```sh
python3 install.py --agent codex --project /path/to/project
```

| Agent target | Project-local destination | Validation status |
| --- | --- | --- |
| Codex | `.agents/skills/rugui-content/` | Copy installation tested; discovery untested |
| Claude Code | `.claude/skills/rugui-content/` | Copy installation tested; discovery untested |
| Cursor | `.cursor/skills/rugui-content/` | Copy installation tested; discovery untested |
| GitHub Copilot | `.github/skills/rugui-content/` | Copy installation tested; discovery untested |
| Gemini CLI | `.gemini/skills/rugui-content/` | Copy installation tested; discovery untested |
| Windsurf | `.windsurf/skills/rugui-content/` | Copy installation tested; discovery untested |
| Cline | `.cline/skills/rugui-content/` | Copy installation tested; discovery untested |
| OpenCode | `.opencode/skills/rugui-content/` | Copy installation tested; discovery untested |

Replace `codex` with the desired target. If Python is unavailable, create a `rugui-content` directory in the chosen skills location and copy `SKILL.md` and `editorial-workflow.md` into it. Install into only the directories your agent needs to avoid duplicate discovery. The installer refuses to overwrite an existing skill.

For another agent or a customized discovery location:

```sh
python3 install.py --skills-dir /path/to/project/custom-skills
```

For agents without native skill discovery, explicitly ask them to read `SKILL.md` and follow its linked references. This provides a manual instruction fallback, not native skill integration. Root `AGENTS.md`, `CLAUDE.md`, and `GEMINI.md` provide lightweight entry points when working in this repository.

## Example requests

- “Use rugui-content to turn these notes into a 600-word newsletter for engineering leaders.”
- “Adapt this article into three LinkedIn posts without adding unsupported claims.”
- “Rewrite this video script in Mandarin, keeping its technical meaning and a conversational tone.”

## Validation before claiming native support

For each supported agent/version: install into a clean project; confirm discovery; invoke the skill on a supplied-source rewrite; verify that the reference file loads; test with research unavailable; and record the version, settings, and result. Also check that drafting does not trigger publishing. Structural validation and successful file copies alone do not establish behavioral compatibility.

## Layout

- `SKILL.md` and `editorial-workflow.md`: canonical portable instructions.
- `install.py`: optional project-local installer, standard library only.
- `AGENTS.md`, `CLAUDE.md`, `GEMINI.md`: repository entry points.

Content strategy and brand-specific voice can be added as optional references without tying the shared skill to a single agent.
