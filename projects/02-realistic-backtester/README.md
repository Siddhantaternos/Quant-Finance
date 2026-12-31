# Project 2 — Realistic Trading Backtester

**Goal:** an engine that simulates real market friction honestly.

## Features
- [ ] Explicit brokerage, STT and fees
- [ ] Bid-ask slippage model
- [ ] Strict chronological event loop with **zero look-ahead bias**
- [ ] Walk-forward validation
- [ ] `pytest` suite proving no look-ahead

## Metrics to publish
Sharpe ratio · max drawdown · turnover · equity curves · failure-case breakdown (where the strategy loses and why).

> Simulation only. Past or simulated results do not guarantee live performance.
