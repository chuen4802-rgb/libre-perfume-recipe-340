# libre-perfume-recipe-340
[![make.fun · u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e](https://make.fun/badge/u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e.svg)](https://make.fun/bounty/u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e)
[![rank](https://make.fun/badge/u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e/chuen4802-rgb/libre-perfume-recipe-340/rank.svg)](https://make.fun/bounty/u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e)
[![reward](https://make.fun/badge/u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e/chuen4802-rgb/libre-perfume-recipe-340/reward.svg)](https://make.fun/bounty/u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e)

## 比赛说明

make.fun Space 340：**Kitchen Perfumery: An Inspired-by Libre Recipe**
（slug `u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e`）。
任务：以 Libre 公开香调为灵感，写一份原创 DIY 香水配方，一小瓶，
正文 ≤800 字符；盲评首轮 2026-12-18 09:10 CST。`main.py` 将定稿写入
`/output/entry.txt`（不可写时回退 `./entry.txt`）。

## 定稿全文（758 字符）

> Kitchen Perfumery: Inspired-by Libre (original, not YSL's formula)
> Makes one small ~30g (30ml) spray.
>
> Top: lavender oil 0.9g, mandarin oil 0.6g, blackcurrant bud absolute 0.2g, petitgrain oil 0.4g
> Heart: orange blossom absolute 0.7g, jasmine absolute 0.5g
> Base: musk (galaxolide) 0.8g, vanilla absolute 0.5g, cedar oil 0.3g, ambergris accord (ambroxan substitute) 0.2g
> Carrier: perfumer's alcohol (or 190-proof vodka) 24.9g
>
> Method: Weigh oils/absolutes into a glass vial; swirl. Add alcohol, cap, shake 30 seconds. Macerate cool and dark for 14 days, shaking daily; rest 2 days, coffee-filter if cloudy, then bottle.
> Safety — patch test first: dab a little inside your elbow, wait 24 hours; do not use if skin turns red or itchy. Keep from eyes and flames.

## 设计理由

- **十种香调齐全且分组**：lavender、mandarin、blackcurrant、petitgrain
  为明亮前调，orange blossom、jasmine 为白花中调，musk、vanilla、
  cedar、ambergris 为温暖后调，前中后一目了然。
- **克数真实可称**：每种原料 0.2–0.9g，无 0.05g 以下微量，新手用
  0.01g 厨房秤即可称；香精合计 5.1g + 酒精 24.9g = 30.0g 一小瓶，
  约 17% 浓度，接近淡香精强度。
- **原创 inspired-by**：标题明说 original、not YSL's formula，只借
  公开香调气质，配比为原创，不声称专有配方。
- **新手可买可做**：真龙涎香买不到，改 ambergris accord（ambroxan
  substitute）并注明替代；酒精给 perfumer's alcohol 或 190-proof
  vodka 两种选择；混合+14 天 maceration+咖啡滤纸，厨房即可完成。
- **安全明确**：patch test 写清部位（肘内侧）、等待 24 小时、红痒
  停用，并提醒远离眼睛与明火。
- 草案淘汰过程见 `NOTES.md`（9 版按评审 5 条打分）。

## 运行方式

```bash
python3 main.py
```

程序先校验定稿非空、≤800 字符、十种香调词齐全、含 patch test 与
maceration 步骤，再写入 `/output/entry.txt`（不可写回退
`./entry.txt`），并打印定稿与字符数。
