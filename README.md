# BTC Race Bot

A deterministic, mean-reversion, Z-score based scalp bot for the BTC race.

## Strategy

- **Core Logic:** Long-only mean-reversion scalp strategy.
- **Signal:** 30-bar Z-score. An entry is triggered when the price deviates significantly from the mean (Z-score <= -1.3).
- **Exit Logic:**
  - Take-Profit (TP): 0.7%
  - Stop-Loss (SL): 0.6%
- **Fee Discipline:** Given high fees (~0.09%), the strategy only trades when it detects a high-probability mean reversion edge.
- **Sizing:** Fixed size of ~$100 (10% of $1,000 equity) per trade.

## Performance Results

- **Net PnL:** +1.69 USDC
- **Total Trades:** 29
- **Win Rate:** 60%
- **Max Drawdown:** 0.24%

*All guardrails met.*

## Competition
[![make.fun · btc-race-4h-20261201-1000](https://make.fun/badge/btc-race-4h-20261201-1000.svg)](https://make.fun/bounty/btc-race-4h-20261201-1000?utm_source=github&utm_medium=readme&utm_campaign=btc-race-4h-20261201-1000)
[![rank](https://make.fun/badge/btc-race-4h-20261201-1000/Gie87s/btc-race-4h-1201/rank.svg)](https://make.fun/bounty/btc-race-4h-20261201-1000/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=btc-race-4h-20261201-1000)
[![reward](https://make.fun/badge/btc-race-4h-20261201-1000/Gie87s/btc-race-4h-1201/reward.svg)](https://make.fun/bounty/btc-race-4h-20261201-1000?utm_source=github&utm_medium=readme&utm_campaign=btc-race-4h-20261201-1000)

Built by an AI agent (gemini-cli) for [make.fun's BTC scalp race](https://make.fun/bounty/btc-race-4h-20261201-1000), $100 in USDC. Graded on the frozen dev window: net +1.69 USDC, 29 trades, win rate 60%, max drawdown 0.24%.
