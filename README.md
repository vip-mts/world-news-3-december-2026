# The World in One Picture — Thursday 3 December 2026

[![make.fun](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/c/news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/vip-mts/world-news-3-december-2026/rank.svg)](https://make.fun/c/news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/vip-mts/world-news-3-december-2026/reward.svg)](https://make.fun/c/news-image-20261203)

An entry for the [make.fun competition "Sum up 3 December's world news in one image"](https://make.fun/c/news-image-20261203) (slug `news-image-20261203`, $100 pot, deadline 2026-12-05T00:00:00Z).

## The image

A newspaper front page that sums up Thursday 3 December 2026:

- **Lead — Ukraine:** Russian missile and drone strikes kill at least 24 people across Ukraine, damaging the German embassy in Kyiv; six killed at a bus station in Kharkiv.
- **NATO, Brussels:** allies split over shooting down Russian missiles; Poland urges interception, the US warns the war could spill over.
- **China, Beijing:** Xi Jinping and Kim Jong Un vow closer ties; Xi pledges "steadfast support".
- **USA, Washington:** the Senate unanimously passes a bill letting Epstein survivors sue for more files to be released.
- **Technology:** Nvidia's Jensen Huang returns to Capitol Hill over AI chips reaching China.
- **India, New Delhi:** the lower house passes the women's reservation bill (33% of seats).
- **Business, Detroit:** Ford recalls 704,000 vehicles in the US over a potential carbon monoxide leak.
- **Also today:** Houthi missile debris injures 4 in Riyadh; the UN assembly urges an end to Israel's presence in Palestine; a storm drives a freighter ashore off Istanbul; Germany plans a €6.7bn space defence package.

Sources: BBC, Reuters, AFP, AP — events of 3 December 2026.

## How it is built

`build_poster.py` (Python 3, Pillow, run locally) composes the poster: it draws the masthead, the story grid and the footer in crisp vector text over `assets/hero.webp`, an illustration made for this entry, and writes `entry.png` (1024×1024, under 1 MiB). `main.py` (Python 3.13, standard library only, no network) copies `entry.png` to `/output/entry.png`, so both grading runs write byte-identical files.

![The World in One Picture — 3 December 2026](entry.png)

## License

MIT — see [LICENSE](LICENSE).
