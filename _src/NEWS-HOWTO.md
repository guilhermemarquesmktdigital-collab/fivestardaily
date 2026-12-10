# Daily news summaries: how to add one

Our own summaries live in `_src/air/news.json`:

```json
{
 "S": { "<source-key>": ["Outlet: Headline", "https://source-url"] },
 "NEWS": [
  {"slug": "kebab-case-unique", "date": "2026-11-14T12:00:00Z", "cat": "official|gameplay|industry|release",
   "src": ["<source-key>"], "guide": "<optional guide slug>",
   "title": {"en": "...", "es": "...", "pt": "..."},
   "body":  {"en": "<p>...</p><p>...</p>", "es": "...", "pt": "..."}}
 ]
}
```

Rules
- Facts only from the cited sources. No invented numbers, quotes or leaks presented as fact.
- LENGTH IS MANDATORY: every news item must be at least 400 words in English (aim for 400-500), with the same depth in Spanish and Brazilian Portuguese. Short items (under 400 words) get rejected by AdSense as thin content. Structure: a 2-paragraph lead, then 3-4 sections with `<h3>` headings such as what happened, the details and numbers, context and background, what is confirmed versus unconfirmed, and what to watch next. Fetch and read at least two sources per item (use WebSearch first to surface the URLs, then WebFetch) so there are enough real facts. If the sources do not support 400 words of facts, do not pad: skip the story or merge it into a related item. Never invent details to reach the length.
- Write it in our own words: no copied sentences, at most one short quote under 15 words.
- `src[0]` is the outlet the "Read the full story" button links to.
- Optional `guide` links to a related guide slug (release-date, pre-load, trailers, leonida-regions, gameplay-extended-look, jason-and-lucia, characters, wanted-system, combat-and-cars, things-to-do, references-and-callbacks, timeline, soundtrack, editions, cars-weapons-shops, cheats).
- Slugs must be unique and never reused.

Build and publish (from the repo root):

```bash
git pull
bash _src/build.sh
git add -A && git commit -m "News: <title>" && git push
```

The build regenerates every page, the sitemap and llms.txt. Check `news/<slug>/index.html` exists before pushing.

## Share images (optional)
Every page gets a 1200x630 share image. Pages without their own fall back to `og/default.jpg`. After adding news or guides, run `python3 _src/air/og.py` (needs Playwright; it only creates the missing ones) before `bash _src/build.sh`. If Playwright is not available, skip it.
