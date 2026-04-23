"""
Publish the Taiwan companion visuals to Datawrapper.

Usage:
    DATAWRAPPER_API_TOKEN=... python3 publish.py
    # or
    python3 publish.py --token <token>

Environment: only needs Python 3.8+ and the `requests` package
(`pip install requests`). No other dependencies.

On success it prints a markdown table of chart IDs, edit URLs and
public URLs, and writes the same to published_charts.md.
"""

from __future__ import annotations

import argparse
import json
import os
import sys
import time
from pathlib import Path

import requests

API = "https://api.datawrapper.de/v3"
REPO = Path(__file__).resolve().parent
CHARTS_FILE = REPO / "charts.json"
OUTPUT_FILE = REPO / "published_charts.md"


def auth_headers(token: str, content_type: str = "application/json") -> dict:
    return {
        "Authorization": f"Bearer {token}",
        "Content-Type": content_type,
        "Accept": "application/json",
    }


def create_chart(token: str, spec: dict) -> dict:
    body = {
        "title": spec["title"],
        "type": spec["type"],
        "folderId": spec.get("folderId"),
    }
    body = {k: v for k, v in body.items() if v is not None}
    r = requests.post(f"{API}/charts", headers=auth_headers(token), data=json.dumps(body), timeout=30)
    r.raise_for_status()
    return r.json()


def upload_data(token: str, chart_id: str, csv: str) -> None:
    r = requests.put(
        f"{API}/charts/{chart_id}/data",
        headers=auth_headers(token, "text/csv"),
        data=csv.encode("utf-8"),
        timeout=30,
    )
    r.raise_for_status()


def patch_metadata(token: str, chart_id: str, payload: dict) -> None:
    r = requests.patch(
        f"{API}/charts/{chart_id}",
        headers=auth_headers(token),
        data=json.dumps(payload),
        timeout=30,
    )
    r.raise_for_status()


def publish_chart(token: str, chart_id: str) -> dict:
    r = requests.post(f"{API}/charts/{chart_id}/publish", headers=auth_headers(token), timeout=60)
    r.raise_for_status()
    return r.json()


def run(token: str) -> None:
    specs = json.loads(CHARTS_FILE.read_text())
    results = []
    for idx, spec in enumerate(specs, 1):
        slug = spec["slug"]
        print(f"[{idx}/{len(specs)}] {slug}: creating...", flush=True)
        chart = create_chart(token, spec)
        chart_id = chart["id"]

        print(f"  -> {chart_id} uploading data...", flush=True)
        upload_data(token, chart_id, spec["csv"])

        patch_body = {
            "title": spec["title"],
            "metadata": spec.get("metadata", {}),
        }
        if spec.get("theme"):
            patch_body["theme"] = spec["theme"]
        patch_metadata(token, chart_id, patch_body)

        print("  -> publishing...", flush=True)
        pub = publish_chart(token, chart_id)
        public_url = (
            pub.get("data", {}).get("publicUrl")
            or pub.get("publicUrl")
            or f"https://www.datawrapper.de/_/{chart_id}/"
        )
        edit_url = f"https://app.datawrapper.de/chart/{chart_id}/visualize"
        results.append({
            "slug": slug,
            "title": spec["title"],
            "id": chart_id,
            "edit": edit_url,
            "public": public_url,
        })
        # Be polite to the API
        time.sleep(0.5)

    lines = ["# Published Taiwan charts\n", "| # | Slug | Title | Edit | Public |", "|---|---|---|---|---|"]
    for i, r in enumerate(results, 1):
        lines.append(f"| {i} | `{r['slug']}` | {r['title']} | [edit]({r['edit']}) | [live]({r['public']}) |")
    OUTPUT_FILE.write_text("\n".join(lines) + "\n")
    print("\nAll done. Wrote", OUTPUT_FILE)
    for r in results:
        print(f" - {r['slug']}: {r['public']}")


def main() -> int:
    p = argparse.ArgumentParser()
    p.add_argument("--token", default=os.environ.get("DATAWRAPPER_API_TOKEN"))
    args = p.parse_args()
    if not args.token:
        print("error: set DATAWRAPPER_API_TOKEN env var or pass --token", file=sys.stderr)
        return 2
    run(args.token)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
