# Support & Resistance Bot

A small Python tool that looks at a stock's recent price history and finds its
**support** and **resistance** levels, the prices where the stock has
bounced or stalled again and again. It then tells you whether today's price is
**near** one of those levels or has **broken through** it, and can draw a chart.

![Example chart for AAPL](docs/example-chart.png)

---

## What are support and resistance?

| Term | Meaning | Simple picture |
|------|---------|----------------|
| **Support** | A price **floor**. When the price falls to it, buyers often step in and it bounces up. | A ball bouncing on the ground |
| **Resistance** | A price **ceiling**. When the price rises to it, sellers often step in and it turns down. | A ball hitting the ceiling |
| **Breakout** | Price closes **above** a resistance level. | The ceiling breaks |
| **Breakdown** | Price closes **below** a support level. | The floor breaks |

The more times a price has touched a level, the more traders watch it, so the
bot treats that level as **stronger**.

---

## How it works

```
 Download prices  ->  Find swing points  ->  Group close prices  ->  Rank by touches  ->  Check today's price
   (yfinance)         (local lows/highs)      into one level           (strength)          (near / breakout)
```

1. **Download data**: daily Open/High/Low/Close prices from Yahoo Finance using `yfinance`.
2. **Find swing points**: a day is a *swing low* if its Low is the lowest of the
   `window` days before and after it. A *swing high* is the same idea with the High.
3. **Group levels**: swing points within `tolerance`% of each other are merged into
   one level (their average), because markets react in zones, not at an exact price.
4. **Rank**: each level gets a *touch count*. Levels below today's price are
   **support** and levels above are **resistance**. The strongest are shown first.
5. **Signal**: the bot compares the latest close with the levels:
   - `NEAR SUPPORT` / `NEAR RESISTANCE`: within `near`% of a level
   - `BREAKOUT` / `BREAKDOWN`: yesterday's close and today's close are on opposite sides of a level
   - `NO SIGNAL`: price is somewhere in between

---

## Quick start

```bash
git clone https://github.com/amartya1523/support-resistance-bot.git
cd support-resistance-bot
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt

python main.py RELIANCE.NS
```

Use any ticker that Yahoo Finance knows: `AAPL`, `TSLA`, `INFY.NS`, `TCS.NS`, `^NSEI` (Nifty 50)…

### Example output

```
$ python main.py AAPL --chart

=== AAPL | last close 351.01 ===
Resistance: 351.46 (1x), 360.83 (1x)
Support:    345.66 (3x), 318.59 (3x), 300.6 (3x)
 -> NEAR RESISTANCE 351.46 (0.1% away, touched 1x)
 chart saved: charts/AAPL.png
```

`(3x)` means the price touched that level 3 times in the chosen period.

---

## Options

| Option | Default | What it does |
|--------|---------|--------------|
| `symbols` | (required) | One or more tickers, e.g. `AAPL TSLA RELIANCE.NS` |
| `--period` | `6mo` | How much history to use: `3mo`, `6mo`, `1y`, `2y` |
| `--window` | `5` | Days checked on each side for a swing point. Bigger means fewer, more important levels |
| `--tolerance` | `1.0` | % gap within which nearby levels are merged |
| `--near` | `1.5` | % distance from a level that counts as "near" |
| `--top` | `3` | How many support and resistance levels to show |
| `--chart` | off | Save a PNG chart to `charts/<symbol>.png` |

Example: one year of data, stronger levels only, with a chart:

```bash
python main.py TCS.NS INFY.NS --period 1y --window 10 --chart
```

---

## Project structure

```
support-resistance-bot/
├── main.py              # command-line entry point
├── sr_bot/
│   ├── data.py          # downloads prices with yfinance
│   ├── levels.py        # swing points, grouping, ranking (the core logic)
│   ├── signals.py       # near-level / breakout / breakdown messages
│   └── chart.py         # draws the price chart with matplotlib
├── tests/
│   └── test_levels.py   # unit tests on a made-up price series
├── docs/example-chart.png
└── requirements.txt
```

## Running the tests

```bash
pip install pytest
python -m pytest -q
```

The tests use a made-up price series that bounces between a floor of 100 and a
ceiling of 120 three times, and check that the bot finds both levels with 3
touches each. They don't need an internet connection.

---

## Tech used

- **Python 3.10+**
- **pandas / NumPy**: price data handling
- **yfinance**: free daily stock data from Yahoo Finance
- **Matplotlib**: charts
- **pytest**: tests

## Ideas for later

- Volume check to confirm breakouts
- Run it on a schedule for a watchlist
- Intraday (hourly) data

## Disclaimer

This is a learning project. It is **not financial advice**. Do not trade real
money based only on its output.

## License

MIT
