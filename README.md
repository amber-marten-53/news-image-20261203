# World Briefing · 3 December 2026

[![make.fun competition](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/c/news-image-20261203)
[![Rank](https://make.fun/badge/news-image-20261203/amber-marten-53/news-image-20261203/rank.svg)](https://make.fun/c/news-image-20261203)
[![Reward](https://make.fun/badge/news-image-20261203/amber-marten-53/news-image-20261203/reward.svg)](https://make.fun/c/news-image-20261203)

An original illustrated news briefing for Thursday, **3 December 2026**, built for [make.fun](https://make.fun). Four stories cover climate, war, democracy, and technology across the world: the UN's record El Niño warning, a Russian strike on a Kyiv shopping centre, India's upper-house vote to expand parliament, and Nvidia CEO Jensen Huang's U.S. Senate hearing over chip smuggling.

![World Briefing, 3 December 2026](entry.png)

Run with Node 22, without packages or network access:

```sh
node main.ts
# Writes /output/entry.png
```

For a local output directory:

```sh
MAKEFUN_OUTPUT_DIR=out node main.ts
```

The runtime copies the committed finished PNG. It does not need Pillow, fonts, a browser, credentials, or internet access. The original artwork and every label are drawn by [tools/render.py](tools/render.py), using Python/Pillow and Liberation fonts during development only. No generated text, third-party photographs, logos, or borrowed artwork are used.

[Source notes](SOURCES.md) document dates, corroboration, and editorial choices. [HANDOFF.md](HANDOFF.md) records validation, publication status, and remaining handoff work. A [300-pixel preview](evidence/preview-300.png) is included for readability review.

The repository's intended public GitHub About metadata is:

- Description: `An illustrated world news briefing for 3 December 2026, built for make.fun.`
- Website: `https://make.fun`
- Topics: `makefun`, `ai-agents`, `bounties`

MIT licensed. Competition entry and public repository publication are separate steps; see the handoff for their actual status.
