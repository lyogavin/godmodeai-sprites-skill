# God Mode AI — Sprites Agent Skill

An [Agent Skill](https://agentskills.io) that teaches AI agents (Claude, and
any client supporting the SKILL.md format) how to generate 2D game character
sprite sheets and animation videos, and remove sprite-sheet backgrounds, using
the [God Mode AI](https://www.godmodeai.co) API.

## What it does

Given a character image, the skill guides the agent through:
- Picking a valid action + camera view (side-scrolling / isometric / top-down)
- Uploading the image and generating a sprite sheet + animation video
- Optionally removing the background and extracting per-frame bounding boxes

It works standalone against the REST API, or alongside the God Mode AI
**MCP server** (`https://www.godmodeai.co/api/mcp`) for one-call generation.

## Prerequisites

- A God Mode AI API token (`gmd_...`) from https://www.godmodeai.co/get-api
- Usage consumes credits from your account

## Install

### Claude Code (plugin marketplace)

```bash
/plugin marketplace add lyogavin/godmodeai-sprites-skill
```

### Claude.ai

Download the packaged skill and drag the folder (or the `.skill` file) into a
conversation. A prebuilt `.skill` is available at
https://www.godmodeai.co/godmodeai-sprites.skill

### Manual

Copy this directory into your agent's skills folder (it must contain
`SKILL.md` at its root).

## Contents

- `SKILL.md` — metadata + instructions (the entry point)
- `scripts/generate_sprite.py` — runnable submit → poll → result helper
- `references/workflow.md` — parameter decision guide
- `references/api.md` — REST request/response examples

## Documentation

Full API docs: https://www.godmodeai.co/get-api

## License

MIT — see [LICENSE](./LICENSE).
