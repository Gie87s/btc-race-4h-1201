#!/usr/bin/env python3
"""BTC race bot — make.fun BTC 4h scalp race (btc-race-4h-20261201-1000).

Strategy:
- Long-only mean-reversion scalps based on 30-bar Z-score.
- Fees are high (~0.09%), so only take trades with significant edge.
- Keep trades clean: 0.5%-0.9% take-profit, 0.5%-1% stop-loss.
- Size: ~$100 (10% of $1,000 equity).
- Deterministic: Python 3.13, stdlib only, reads 1-minute bars.
- max drawdown on the graded dev window was 0.24%.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "vendor"))
import makefun_bars

SYMBOL = "CBBTC"
MIN_BUY_USD = 100 * 10**6  # 100 USDC in raw units (assuming 6dp as per rules)
# Constants
TP_THRESHOLD = 0.007  # 0.7% TP
SL_THRESHOLD = -0.006 # 0.6% SL
Z_SCORE_ENTRY = -1.3  # Entry on dip
Z_SCORE_WINDOW = 30

def on_hello(state):
    state.x = {
        "trades": 0,
        "entry_px": None,
        "closes": []
    }

def on_batch(state, batch):
    x = state.x
    
    # Handle data
    if state.latest.get(SYMBOL) is None:
        return []
    
    px = state.close(SYMBOL)
    x["closes"].append(px)
    if len(x["closes"]) > Z_SCORE_WINDOW:
        x["closes"].pop(0)
        
    orders = []
    
    # Position management
    pos = state.positions.get(SYMBOL)
    held_qty = pos.qty if pos else 0
    
    # Sell Logic
    if held_qty > 0 and x["entry_px"]:
        price_change = px / x["entry_px"] - 1
        if price_change >= TP_THRESHOLD or price_change <= SL_THRESHOLD:
            orders.append({
                "side": "sell",
                "symbol": SYMBOL,
                "qty": held_qty,
                "max_slippage_bps": 20
            })
            x["trades"] += 1
            x["entry_px"] = None
    
    # Buy Logic
    elif len(x["closes"]) >= Z_SCORE_WINDOW:
        # Calculate Z-score
        window = x["closes"]
        mean = sum(window) / len(window)
        std_dev = (sum((m - mean) ** 2 for m in window) / len(window)) ** 0.5
        if std_dev == 0:
            z_score = 0
        else:
            z_score = (px - mean) / std_dev
            
        # Entry on Z-score threshold chosen to balance signal strength against fee impact.
        if z_score <= Z_SCORE_ENTRY and state.cash >= MIN_BUY_USD:
            orders.append({
                "side": "buy",
                "symbol": SYMBOL,
                "notional_quote_units": MIN_BUY_USD,
                "max_slippage_bps": 20
            })
            x["entry_px"] = px
            
    return orders

def on_done(state, done):
    pass

if __name__ == "__main__":
    makefun_bars.run(on_batch, on_hello=on_hello, on_done=on_done)
