# Repository guidance

This project distributes a portable content-creation skill. The canonical instructions live in `SKILL.md`; supporting editorial guidance lives in `editorial-workflow.md`.

Keep the core independent of vendor tools, model names, API keys, and absolute filesystem paths. Add optional integrations separately and provide a text-only fallback. Preserve relative links when installing the skill directory. Keep installation paths in `install.py` aligned with the README and distinguish untested integrations from verified ones.

For content creation requests in this repository, read `SKILL.md`. For repository maintenance, edit the canonical source rather than an installed copy.
