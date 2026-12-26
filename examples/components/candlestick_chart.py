import random

import cui

rng = random.Random(4)
price = 100.0
candles = []
for _ in range(40):
    close = price + rng.uniform(-4, 4.4)
    high, low = max(price, close) + 2, min(price, close) - 2
    candles.append(cui.Candle(price, high, low, close, rng.uniform(1e3, 9e3)))
    price = close


def build(ui: cui.Context) -> None:
    with ui.column(pad=20, gap=12):
        ui.candlestick("price", candles, height=270)


cui.App("Candlestick chart", 640, 320).run(build)
