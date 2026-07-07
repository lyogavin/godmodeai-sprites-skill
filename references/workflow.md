# Workflow & decision guide

## Deciding parameters

1. **Determine the camera view** the user wants:
   - Platformer / side view → `side-scrolling`
   - Isometric / 2.5D → `isometric`
   - Top-down / RTS → `topDown`
2. **Fetch the live action catalog** (`list_actions` tool or
   `GET /actions/catalog`). Pick an `action_id` whose `view_type` matches.
   Do not invent `action_id`s — they are validated server-side and an invalid
   one returns `400`.
3. **Isometric only**: choose a `direction` (default `DownRight`). Match the
   facing the user asked for.
4. **Get a public `image_url`.** If the user gave a local file, upload it via
   `upload_image` (MCP) or `POST /files/file/local` (REST) and use the
   returned URL.

## Generation flow

1. Submit the sprite request.
2. Poll status until `COMPLETED` or `FAILED`. Generation typically takes tens
   of seconds to a few minutes; the job runs in a global queue.
3. On `COMPLETED`, return `generation_url` (animation video) and
   `sprite_sheet_url` (sprite sheet image) to the user.

With the MCP `generate_sprite` tool this is one call (it waits by default). If
it returns a "still processing" note with a `request_id`, call
`get_sprite_result` until it completes.

## Optional: clean the sprite sheet

After generation, feed `sprite_sheet_url` into `remove_background` (or
`POST /bg-removal`) to get a transparent sprite sheet plus per-frame bounding
boxes for slicing in an engine.

## Tips

- `auto_repose: true` normalizes the character pose before animating; useful
  when the source image is in an awkward pose.
- Use `seed` for reproducible output.
- Rate limits are per token per minute and depend on the account's API tier.
