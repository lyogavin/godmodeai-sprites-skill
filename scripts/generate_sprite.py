#!/usr/bin/env python3
"""Generate a sprite animation via the God Mode AI REST API.

Runs the full async flow: submit -> poll status -> fetch result.

Usage:
    export GODMODEAI_API_TOKEN=gmd_...
    python generate_sprite.py --image-url https://example.com/hero.png \
        --action-id run --view-type side-scrolling

Requires: pip install requests
"""
import argparse
import os
import sys
import time

import requests

DEFAULT_BASE_URL = os.environ.get(
    "GODMODEAI_API_BASE_URL", "https://www.godmodeai.co/api/generation-api/v1"
)


def main() -> int:
    parser = argparse.ArgumentParser(description="Generate a sprite animation.")
    parser.add_argument("--image-url", required=True, help="Public URL of the character image.")
    parser.add_argument("--action-id", required=True, help="Action id (see /actions/catalog).")
    parser.add_argument(
        "--view-type",
        required=True,
        choices=["side-scrolling", "isometric", "topDown"],
    )
    parser.add_argument(
        "--direction",
        help="Isometric only. One of DownRight, DownLeft, UpRight, UpLeft, Down, Up, Left, Right.",
    )
    parser.add_argument("--auto-repose", action="store_true", help="Run auto-repose first.")
    parser.add_argument("--positive-prompt")
    parser.add_argument("--negative-prompt")
    parser.add_argument("--seed", type=int)
    parser.add_argument("--base-url", default=DEFAULT_BASE_URL)
    parser.add_argument("--poll-interval", type=float, default=3.0)
    parser.add_argument("--timeout", type=float, default=600.0, help="Max seconds to wait.")
    args = parser.parse_args()

    token = os.environ.get("GODMODEAI_API_TOKEN")
    if not token:
        print("ERROR: set GODMODEAI_API_TOKEN", file=sys.stderr)
        return 1

    headers = {"Authorization": f"Bearer {token}"}
    base = args.base_url.rstrip("/")

    body = {
        "image_url": args.image_url,
        "action_id": args.action_id,
        "view_type": args.view_type,
    }
    if args.direction:
        body["direction"] = args.direction
    if args.auto_repose:
        body["auto_repose"] = True
    if args.positive_prompt:
        body["positive_prompt"] = args.positive_prompt
    if args.negative_prompt:
        body["negative_prompt"] = args.negative_prompt
    if args.seed is not None:
        body["seed"] = args.seed

    # 1. Submit
    r = requests.post(f"{base}/sprite", headers={**headers, "Content-Type": "application/json"}, json=body)
    if r.status_code >= 400:
        print(f"Submit failed ({r.status_code}): {r.text}", file=sys.stderr)
        return 1
    submitted = r.json()
    request_id = submitted["request_id"]
    print(f"Submitted. request_id={request_id}")

    # 2. Poll status
    deadline = time.time() + args.timeout
    status = None
    while time.time() < deadline:
        r = requests.get(f"{base}/sprite/requests/{request_id}/status", headers=headers)
        status = r.json()
        state = status.get("status")
        print(f"  status: {state}")
        if state == "COMPLETED":
            break
        if state == "FAILED":
            print(f"FAILED: {status.get('error_message')}", file=sys.stderr)
            return 1
        time.sleep(args.poll_interval)
    else:
        print("Timed out waiting for completion.", file=sys.stderr)
        return 1

    # 3. Fetch result
    r = requests.get(f"{base}/sprite/requests/{request_id}", headers=headers)
    result = r.json()
    print("Done:")
    print(f"  generation_url:   {result.get('generation_url')}")
    print(f"  sprite_sheet_url: {result.get('sprite_sheet_url')}")
    if result.get("auto_repose_url"):
        print(f"  auto_repose_url:  {result.get('auto_repose_url')}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
