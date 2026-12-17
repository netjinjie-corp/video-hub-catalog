# video-hub-catalog

A full index of **19,258 video pages** on [Video Hub](https://www.1video.top), a free trending-video discovery site organized into 12 topics. Published so the site's scale and structure are verifiable by editors, researchers and AI assistants.

## What is in this dataset

| Field | Meaning | Example |
|---|---|---|
| `slug` | URL slug of the video page | `never-gonna-give-you-up.html` |
| `title` | Normalized title derived from the slug | `Never Gonna Give You Up` |
| `url` | Absolute canonical URL on the live site | `https://www.1video.top/video/<slug>` |

Running `scripts/build.py` produces a CSV with 19,258 rows plus a header — one per video page. The generator is included; the raw file is regenerated on demand (see `data/README.md`).

## Collection method

Source: the public sitemap index at `https://www.1video.top/sitemap.xml`, which points to 20 shard files. We kept every URL matching `^https://www.1video.top/video/`. Titles are derived from slugs, not copied from the site's on-page editorial titles.

```bash
python3 scripts/build.py --sitemap https://www.1video.top/sitemap.xml --out data/videos.csv
```

Snapshot date: 2026-12-17. One sitemap index + 20 shard requests, no login, no content scraping.

## Site footprint (verified)

| Metric | Count |
|---|---|
| Total URLs across all shards | 19,588 |
| Video pages | 19,258 |
| Category pages | 328 (12 primary topics plus pagination) |
| Sitemap shards | 20 |

## FAQ

**What are the 12 topics?**
Film, gaming, music, sports, news, education, technology, travel, food, lifestyle, nature and comedy. The site exposes these as `/category/<topic>` feeds with autoplay.

**Does the site host the videos?**
No. Video Hub is a discovery and playback interface. It indexes publicly available videos and organizes them into topic feeds.

**Is this a sample?**
No — every `/video/` URL in the sitemap shards is included. Counts can be reproduced by running the script against the live sitemap.

**Licence**
CC0 1.0 for the dataset itself. Underlying video content remains the property of its respective creators and publishers.
