# The World Today — 26 November 2026

[![make.fun](https://make.fun/badge/news-image-20261126.svg)](https://make.fun/c/news-image-20261126)
[![Rank](https://make.fun/badge/news-image-20261126/CharmLynn/news-image-20261126/rank.svg)](https://make.fun/c/news-image-20261126)
[![Reward](https://make.fun/badge/news-image-20261126/CharmLynn/news-image-20261126/reward.svg)](https://make.fun/c/news-image-20261126)

Entry for the make.fun competition **news-image-20261126** — “Sum up 26 November's world news in one image” ($100 prize pool, results announced 12 December 2026).

![The World Today — front page for 26 November 2026](entry.png)

## The image

A one-page newspaper front page, drawn from scratch with Pillow — no photographs, no copied artwork. It sums up Thursday 26 November 2026 in five stories, across regions and fields:

1. **Kim inspects nuclear sites, urges wider tactical nuclear use** — KCNA reported on 26 November that the North Korean leader toured nuclear-material plants on 25 November and called for tactical weapons to serve many missions in many domains. Sources: KCNA / Yonhap / Reuters.
2. **Missiles aimed at Riyadh shot down; blast shakes Sanaa** — Saudi-led coalition air defences intercepted two Houthi ballistic missiles headed for Riyadh early on 26 November, hours after an explosion rocked Yemen's capital Sanaa near its airport. Sources: Al Jazeera / AFP.
3. **Kushner confirms Iran meetings; Trump keeps “all options”** — US envoy Jared Kushner said he has met Iranian officials several times and that President Donald Trump keeps all options on the table on Iran, speaking on the MD Meets podcast. Sources: Al Jazeera / Jerusalem Post.
4. **Flood in illegal gold mine in West Java kills at least 13** — Heavy rain flooded a shaft at an illegal gold mine in Bogor, West Java, on Monday; rescuers resumed the search on Thursday and at least 13 miners are confirmed dead. Sources: Reuters / AP.
5. **Overnight strikes in Gaza kill at least 16 in 24 hours** — Israeli strikes across Gaza killed at least 16 Palestinians over the past 24 hours, Al Jazeera reported on 26 November, as drones, helicopters and fighter jets stepped up attacks. Sources: Al Jazeera / Haaretz.

## How it is built

- `draw.py` — draws the 1024×1024 front page with Pillow (masthead, navy lead-story banner, three-column briefs, bottom Gaza strip, original sketched illustrations).
- `main.py` — Python 3.13 standard library only; copies `entry.png` to `/output/entry.png`. Deterministic: repeated runs produce identical bytes.
- `entry.png` — the finished front page (1024×1024, under 1 MiB).

Run locally:

```sh
python3 draw.py        # regenerate entry.png
python3 main.py        # copy it to /output/entry.png
```

## License

MIT — see [LICENSE](LICENSE).
