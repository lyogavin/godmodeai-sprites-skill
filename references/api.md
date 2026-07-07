# REST API reference (examples)

Base URL: `https://www.godmodeai.co/api/generation-api/v1`
Auth header (all requests): `Authorization: Bearer <token>`

## Upload a file → public URL

```bash
curl -X POST "$BASE/files/file/local" \
  -H "Authorization: Bearer $TOKEN" \
  -F "file_upload=@character.png"
# -> { "url": "https://.../api-upload/<uuid>.png" }
```

## Sprite generation (3 steps)

```bash
# 1. Submit
curl -X POST "$BASE/sprite" \
  -H "Authorization: Bearer $TOKEN" -H "Content-Type: application/json" \
  -d '{"image_url":"https://...","action_id":"run","view_type":"side-scrolling"}'
# -> 202 { "request_id": "...", "status_url": "...", "response_url": "..." }

# 2. Poll status until COMPLETED / FAILED
curl "$BASE/sprite/requests/<request_id>/status" -H "Authorization: Bearer $TOKEN"

# 3. Get the result
curl "$BASE/sprite/requests/<request_id>" -H "Authorization: Bearer $TOKEN"
```

Completed result:

```json
{
  "status": "COMPLETED",
  "request_id": "...",
  "generation_url": "https://...",
  "sprite_sheet_url": "https://...",
  "auto_repose_url": "https://..."
}
```

Isometric example body (note `direction`):

```json
{ "image_url": "https://...", "action_id": "walking_looping",
  "view_type": "isometric", "direction": "DownRight" }
```

## Background removal (3 steps)

```bash
# 1. Submit
curl -X POST "$BASE/bg-removal" \
  -H "Authorization: Bearer $TOKEN" -H "Content-Type: application/json" \
  -d '{"image_url":"https://...","model":"RMBG-2.0"}'

# 2. Poll status
curl "$BASE/bg-removal/requests/<request_id>/status" -H "Authorization: Bearer $TOKEN"

# 3. Get result
curl "$BASE/bg-removal/requests/<request_id>" -H "Authorization: Bearer $TOKEN"
```

Completed result:

```json
{
  "status": "COMPLETED",
  "model": "RMBG-2.0",
  "total_frames": 12,
  "clean_sprite_sheet_url": "https://...",
  "bbox_overlay_sprite_sheet_url": "https://...",
  "preview_url": "https://...",
  "bounding_boxes": [
    { "x": 100, "y": 50, "width": 80, "height": 120, "frameIndex": 0, "row": 0, "col": 0 }
  ]
}
```

## Catalogs

```bash
curl "$BASE/actions/catalog" -H "Authorization: Bearer $TOKEN"  # action_ids per view
curl "$BASE/models"          -H "Authorization: Bearer $TOKEN"
```

## Error shapes

```json
{ "error": "Invalid API token" }                                     // 401
{ "error": "Rate limit exceeded. Maximum N requests per minute..." } // 429
{ "error": "Missing required fields: image_url, action_id, view_type" } // 400
{ "status": "FAILED", "request_id": "...", "error_message": "Insufficient credits" }
```
