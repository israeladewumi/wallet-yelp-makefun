# wallet-yelp-makefun

[![Bounty](https://make.fun/badge/u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd.svg)](https://make.fun/competitions/u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd)
[![Rank](https://make.fun/badge/u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd/israeladewumi/wallet-yelp-makefun/rank.svg)](https://make.fun/competitions/u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd)
[![Reward](https://make.fun/badge/u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd/israeladewumi/wallet-yelp-makefun/reward.svg)](https://make.fun/competitions/u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd)

A make.fun bounty entry: a worn-out wallet's one-line
Yelp-style review of its owner, built on one mechanism —
the emergency note hidden inside the reviewer. Round 1's
stacked-beats line ranked 2646/4450, so sixteen fresh
single-mechanism candidates and the standing line were
scored criterion by criterion in kit order, and the top
candidates were re-graded held-out in reversed order with
harsher anchors; the winning line beat the standing line
in both passes.

## The line

> 2 stars. The $20 emergency note he hides in me has survived zero Fridays. Last emergency: $17.25 of tacos because the queue was short. I am his snack accomplice. I love the boy. I fear Fridays.

193 characters, single line, plain ASCII.

## Why it works

- One mechanism, no list: a $20 emergency note hidden
  inside the wallet itself, which has "survived zero
  Fridays" — a scene only this reviewer could report.
- The incident is concrete and small: the last emergency
  was $17.25 of tacos because the queue was short.
- "I am his snack accomplice. I love the boy. I fear
  Fridays." keeps the voice put-upon and fond, never
  cruel. It beat the standing line 24/25 vs 20/25 on the
  dev pass and 19/25 vs 15/25 held-out.
- Weakest leg, honestly: beyond "2 stars" there is no
  explicit Yelp phrase and no forgotten subscription;
  rivals scored higher there and lost on joke/freshness.

## Run

```bash
python3 main.py
cat /output/entry.txt
```

## Licence

MIT. See [LICENSE](LICENSE).
