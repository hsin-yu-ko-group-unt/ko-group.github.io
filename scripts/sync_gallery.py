#!/usr/bin/env python3
"""Generate _data/gallery.json from the group's shared Google Photos album.

Uses only the Python standard library:

    python3 scripts/sync_gallery.py

Google has no official way to read a shared album, so this reads the album's
public page. If Google changes that page, the script fails without writing and
the site keeps showing the last gallery.
"""
import html
import json
import pathlib
import re
import sys
import urllib.request

ALBUM = ("https://photos.google.com/share/AF1QipM-QvljtsruhcwyHid_zXS4fZNWvyErI8nvgdczcUd0xo8LAcKhV4CFjPQC9A9Vhg"
         "?key=amVpNFJxVkZ5S2E2OXpmZVNXZzBlRUd2VXpuMnBn")
OUT = pathlib.Path(__file__).resolve().parent.parent / "_data" / "gallery.json"
PHOTO = re.compile(r'\["AF1Qip[\w-]+",\["(https://lh3\.googleusercontent\.com/pw/[\w-]+)",(\d+),(\d+)')
TITLE = re.compile(r'<meta property="og:title" content="([^"]*)"')


def main():
    request = urllib.request.Request(ALBUM, headers={"User-Agent": "Mozilla/5.0 (gallery-sync)", "Accept-Language": "en-US"})
    with urllib.request.urlopen(request, timeout=60) as response:
        page = response.read().decode("utf-8")

    photos = [{"src": src, "width": int(width), "height": int(height)}
              for src, width, height in dict.fromkeys(PHOTO.findall(page))]
    title = TITLE.search(page)
    old = json.loads(OUT.read_text("utf-8")) if OUT.exists() else {"photos": []}
    if not title or not photos or len(photos) < len(old["photos"]) / 2:
        sys.exit(f"Found {len(photos)} photos (previously {len(old['photos'])}); nothing written.")

    # Google puts thin spaces around the dash in the date range.
    name = re.sub(r"\s+", " ", html.unescape(title[1])).strip()
    gallery = {"title": name, "url": ALBUM, "photos": photos}
    OUT.write_text(json.dumps(gallery, indent=2, ensure_ascii=False) + "\n", "utf-8")
    before, after = ({p["src"] for p in g["photos"]} for g in (old, gallery))
    added, removed = after - before, before - after
    print(f"{name}: {len(photos)} photos, {len(added)} added, {len(removed)} removed")


if __name__ == "__main__":
    main()
