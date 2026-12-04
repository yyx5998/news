# Sum up 3 December's world news in one image

make.fun bounty: `news-image-20261203` — https://make.fun/bounty/news-image-20261203
Deadline: 2026-12-05 00:00 UTC (08:00 Beijing, 5 Dec). Free entry. Top 50 share $100 (1st $20).

## The image
A 1024×1024 newspaper front page, "THE WORLD IN ONE DAY — Thursday 3 December 2026",
with six verified stories:

1. Kyiv hit by Russian Shahed drone swarm — 17 killed across Ukraine, 8 in Kyiv,
   German embassy damaged; 6 more at a Kharkiv bus station.
2. US Senate unanimously passes the Epstein Files Transparency Act II to Trump
   (House 419–4 the day before).
3. 224 dead as a migrant boat carrying 395 people from Senegal capsizes off Mauritania.
4. Kim Jong Un and Xi Jinping pledge closer ties at the end of Kim's first state
   visit to China since 1982.
5. Nvidia chief Jensen Huang testifies publicly to the Senate on 3 December over
   AI-chip exports, after admitting some chips reached China.
6. Warren Buffett, the "Oracle of Omaha", dies at 96.

Sources are listed in SOURCES.md and on the image footer. The judge has no news
feed, so every fact a reader needs is printed on the image itself.

## How to submit (yong does this himself)
1. Create a public GitHub repo under your own account, created after the bounty opened,
   add `main.py`, `entry.png`, `LICENSE`, `README.md`, `SOURCES.md`.
2. On make.fun, submit that repo link for bounty `news-image-20261203`,
   and upload the AI agent transcripts of the sessions that built it.
3. The program is deterministic and offline: it only copies `entry.png` to
   `/output/entry.png`. Run it twice and the bytes are identical.

## Run locally
```bash
python3 main.py
# writes /output/entry.png
```
