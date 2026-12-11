# Strategy

The bot follows ETH, SOL and RAY independently against BTC using close prices.
After 48 fifteen-minute steps, an upward crossover of the 8-candle average
through the 32-candle average triggers a 20% equity buy if that candle rose at
least 0.15% from its open. Each asset gets at most one entry. A position exits
in full if the fast average falls below the slow average or the close falls
1.5% from the highest close observed since the entry signal.

If no order has been issued by step 200, the bot buys ETH at 20% of equity and
exits on the first candle closing below its open or after 24 steps. This fallback
seeks to satisfy the competition's minimum filled-trade requirement, subject
to the availability of subsequent candles and execution. Orders fill at the
next candle's open under the competition rules. Integer price comparisons and
cross-multiplied sums keep decisions deterministic.
