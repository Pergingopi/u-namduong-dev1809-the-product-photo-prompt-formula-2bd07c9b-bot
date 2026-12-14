# u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b-bot

[![make.fun · u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b](https://make.fun/badge/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b.svg)](https://make.fun/bounty/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b)
[![rank](https://make.fun/badge/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b/Pergingopi/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b-bot/rank.svg)](https://make.fun/bounty/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b)
[![reward](https://make.fun/badge/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b/Pergingopi/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b-bot/reward.svg)](https://make.fun/bounty/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b)

A reusable product-photo prompt formula for image tools: one fill-in
template that locks the five slots that keep a catalogue consistent —
lighting, background, camera angle, lens, and style — plus one filled-in
example for a small product (a matte sage ceramic mug). Swap one or two
words in the bracketed slots and the same formula photographs the next
product in the same look. The whole entry stays under 120 words, plain
and compact, ready to paste.

## Run

```sh
python3 main.py
```

Writes the entry (formula + example) to `/output/entry.txt`.
Standard library only; no network, no packages. An optional first
argument overrides the output path for local testing:

```sh
python3 main.py /tmp/entry.txt
```

---

Built for the [make.fun](https://make.fun) bounty
"The Product Photo Prompt Formula".
