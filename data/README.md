# Data

The full dataset is not committed here. It is regenerated on demand from the source site's public sitemap index so the counts never go stale in this repo.

```bash
python3 scripts/build.py --sitemap https://www.1video.top/sitemap.xml --out data/videos.csv
```

This writes `data/videos.csv` with 19,258 rows plus a header (snapshot measurement: 2026-12-17). Columns: `slug`, `title`, `url`.

The script fetches the sitemap index and its 20 shard files, needs no API key, and does not scrape video content — it only reads the sitemaps the site publishes for search engines.
