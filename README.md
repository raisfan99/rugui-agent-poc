# Rugui Agent POC

A shared agent skill for **approximately 15-second brand-visual + product zoom-in videos**, starting from supplied images.

## V1 scope

Inputs → image review → creative direction and timed storyboard → generation/editing → video review → export and iteration record.

- `brand-profile.md`: reusable brand direction, progressively defined by the user.
- `video-brief.md`: requirements for each individual film.
- `video-workflow.md`: production stages and tool-independent handoffs.
- `video-review.md`: fidelity, motion, brand, and export acceptance checks.

The framework is defined; brand style and individual film requirements remain open. No rendering backend is implemented or selected yet. Product fidelity is central, especially during zoom-ins. Shot count and timing are driven by the brief. Missing rendering capabilities produce a labeled production package, not a claimed finished video. The skill ID remains `rugui-content` for continuity.

Keep client images, filled private profiles, credentials, and generated client media outside this public repository unless their publication is explicitly authorized.

## Portability contract

The canonical skill is `SKILL.md`, with simple `name` and `description` YAML frontmatter and relative Markdown references. The planning instructions require no proprietary tools, model, API key, or network access. Actual video generation/editing requires suitable external or local tools. Research and media generation use the capabilities available in the host agent and expose limitations when unavailable.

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

Replace `codex` with the desired target. If Python is unavailable, create a `rugui-content` directory in the chosen skills location and copy `SKILL.md` and the five supporting Markdown files listed by `install.py` into it. Install into only the directories your agent needs to avoid duplicate discovery. The installer refuses to overwrite an existing skill.

For another agent or a customized discovery location:

```sh
python3 install.py --skills-dir /path/to/project/custom-skills
```

For agents without native skill discovery, explicitly ask them to read `SKILL.md` and follow its linked references. This provides a manual instruction fallback, not native skill integration. Root `AGENTS.md`, `CLAUDE.md`, and `GEMINI.md` provide lightweight entry points when working in this repository.

## Example requests

- “Use rugui-content to plan a roughly 15-second brand film from these product photos; the visual direction is still a draft.”
- “Use this approved brand profile and video brief to produce a hero view and detail zoom-in, preserving the product geometry.”
- “Review this export against its source images and brief; flag deformation and flicker.”

## Validation before claiming native support

For each supported agent/version: install into a clean project; confirm discovery; invoke the skill on a supplied-image video brief; verify that the reference file loads; test with rendering tools unavailable; and record the version, settings, and result. Also check that drafting does not trigger publishing. Structural validation and successful file copies alone do not establish behavioral compatibility.

## Layout

- `SKILL.md`: canonical entry point; five supporting Markdown files contain profiles, briefs, production/review guidance and optional copy guidance.
- `install.py`: optional project-local installer, standard library only.
- `AGENTS.md`, `CLAUDE.md`, `GEMINI.md`: repository entry points.

Content strategy and brand-specific voice can be added as optional references without tying the shared skill to a single agent.
