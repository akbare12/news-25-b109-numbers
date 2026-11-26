# The World Today — 25 November 2026 (Numbers Edition)

[![news-image-20261125](https://make.fun/badge/news-image-20261125.svg)](https://make.fun/bounty/news-image-20261125)
[![rank](https://make.fun/badge/news-image-20261125/akbare12/news-25-b109-numbers/rank.svg)](https://make.fun/bounty/news-image-20261125)
[![reward](https://make.fun/badge/news-image-20261125/akbare12/news-25-b109-numbers/reward.svg)](https://make.fun/bounty/news-image-20261125)

One page, 1024x1024, under 1 MiB, that sums up Wednesday
25 November 2026 in numbers: **50 stories across 10 regions** — 3 heroes,
10 cards, 37 more in ALSO TODAY.

## The angle: NUMBERS

A strip of the 6 biggest numbers of the day runs under the masthead
(Kospi −6.16%, China tariff 20%, 76 hostages freed, 31 dead in Cairo,
9,500 lbs of explosive in Iowa, $740m Solomons pact), and every hero
and card scene carries a big-number badge of its own.

## The three heroes

1. **Trump hits 14 partners with new tariffs** — China 20%, the highest
   rate; EU capped at 15%. Duties may start in January after a hearing.
2. **Kospi crashes 6.16% as the AI rally unwinds** — Samsung −9.87%,
   SK Hynix −11.05%; the 24 Nov rally wiped out in one session.
3. **First foreign astronaut boards Tiangong** — Shenzhou-24 docks in
   3.5 hours; Pakistan's Muhammad Zeeshan Ali, 40, is the first
   foreigner aboard China's station.

## What is on the page

- Masthead: Wednesday 25 November 2026.
- Numbers strip: the 6 biggest numbers of the day.
- 3 heroes, each with a WHY IT MATTERS line.
- DATE CHECK: what was left out because it is dated another day
  (Huawei verdict 24 Nov, PIF Tower strike 24 Nov, Sudan strikes
  24 Nov night).
- 10 cards, each with a mini-scene and a big-number badge
  (Gaza, Cairo, Cartagena, Bogor gold mine, Solomons, Iowa, Abrego
  Garcia, Macy's parade, US GDP, Asia sell-off).
- World map with 13 numbered pins, a six-moment UTC timeline, and a
  HOW SURE legend (C confirmed, R reported, CL claimed).
- ALSO TODAY: 37 more one-line stories, every one carrying its
  certainty letter. Region bar totals 50.

## What is NOT here

Stories dated another day are not presented as 25 Nov news: the Huawei
verdict (24 Nov), the PIF Tower strike (24 Nov) and the Sudan strikes
(24 Nov night) appear only in DATE CHECK as left out, and the Sudan
strikes appear in ALSO TODAY explicitly as "reported 25 Nov".

## How it is built

- `gen.py` renders `entry.png` at build time (Pillow, committed here).
- `main.py` is standard library only: it copies `entry.png` to
  `os.environ.get('MAKEFUN_OUTPUT_DIR', 'out')/entry.png`.

Rebuild locally with:

```sh
python3 gen.py
```

## Sources

Reuters, AP, BBC, CNN, Xinhua, Korea Exchange, pm.gov.au. All figures
verified for Wednesday 25 November 2026. Claims are labelled CL and
never stated as fact.

## License

MIT — see [LICENSE](LICENSE).
