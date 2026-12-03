# The World in One Page — 3 December 2026

[![news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/wr-xie01/news-image-20261203/rank.svg)](https://make.fun/bounty/news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/wr-xie01/news-image-20261203/reward.svg)](https://make.fun/bounty/news-image-20261203)

A broadsheet-style image summing up world news on **Thursday, 3 December 2026** — one lead story, four more in a 2×2 grid, and a closing strip, each with its own line pictogram.

## The six stories

1. **US Senate passes the Epstein Files Transparency Act** — the Senate passed the bill letting survivors, state attorneys general and lawmakers sue the Justice Department for withheld Epstein files; it now sits on President Trump's desk. (CNN; Manila Times, 3 Dec)
2. **Kim Jong Un heads home after a historic state visit to China** — the first state visit to China by a North Korean leader since 1982, after talks with Xi Jinping in Beijing; he boarded his special train in Tianjin. (Free Malaysia Today; Al Jazeera; Yonhap)
3. **Trump urges Congress to approve a $1.5 trillion military budget** — the president said the US must match China's military build-up. (Lokmat Times, 3 Dec)
4. **Haiti reopens its main public hospital** — the General Hospital in Port-au-Prince reopened for the first time since early 2024, when gangs overran it, though gangs still control about 70% of the capital. (AP via Manila Times; Reuters, 3 Dec)
5. **UN launches a Strategic Foresight Hub** — a new UN observatory to help the world spot emerging crises early, from conflict to climate shocks. (Scoop, 3 Dec)
6. **India's Rajya Sabha takes up the delimitation bill** — the upper house began a 16-hour debate on redrawing parliamentary seats by population; the lower house passed the bill 363–166 on Tuesday. (Times Now, 3 Dec)

All six stories happened, or were first reported, on 3 December 2026 (in at least one time zone). Stories from 1–2 December that were still in the news — e.g. the deaths of Warren Buffett and Michael Caine, the EVA Air Taipei–Delhi relaunch, the New Jersey shootings, the Thaksin acquittal, California's suit against Kalshi — were checked and excluded.

## How to run

```sh
python3 generate_image.py   # writes entry.png (1024x1024, <= 1 MiB)
python3 main.py             # copies entry.png to $MAKEFUN_OUTPUT_DIR (default /output)
```

`generate_image.py` is deterministic: two runs produce a byte-identical `entry.png`. `main.py` verifies the PNG signature, the IHDR dimensions (1024×1024) and the 1 MiB size limit before copying.

## License

MIT — see `LICENSE`.
