#!/usr/bin/env python3
"""Regenerate videos.csv from the public sitemap index (20 shards). No API key."""
import argparse, csv, re, urllib.request

APEX = "https://www.1video.top"


def fetch(url):
    req = urllib.request.Request(url, headers={"User-Agent": "open-data-builder/1.0"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.read().decode("utf-8", "replace")


def locs(xml):
    return re.findall(r"<loc>([^<]+)</loc>", xml)


def title_from_slug(slug):
    s = re.sub(r"\.html$", "", slug)
    return re.sub(r"[-_]+", " ", s).strip().title()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--sitemap", default=APEX + "/sitemap.xml")
    ap.add_argument("--out", default="data/videos.csv")
    a = ap.parse_args()

    shards = locs(fetch(a.sitemap))
    urls = []
    for s in shards:
        urls += locs(fetch(s))
    urls = list(dict.fromkeys(urls))
    videos = [u for u in urls if re.match(r"^https://www\.1video\.top/video/", u)]

    rows = []
    for u in videos:
        slug = u.rsplit("/video/", 1)[1]
        rows.append({"slug": slug, "title": title_from_slug(slug), "url": u})

    with open(a.out, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=["slug", "title", "url"])
        w.writeheader()
        w.writerows(rows)
    print(f"Wrote {len(rows)} rows to {a.out}")


if __name__ == "__main__":
    main()
