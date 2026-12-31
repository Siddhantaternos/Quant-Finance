# Project 1 — C++ Limit Order Book & Quoting Bot (flagship)

**Goal:** a low-latency order matching engine built from scratch in C++, plus a simulated quoting bot.

## Features
- [ ] Limit and market orders
- [ ] Price-time priority book
- [ ] Cancel and modify
- [ ] Quoting bot that widens / skews spreads by inventory risk
- [ ] Deterministic replay of order flow for testing

## Metrics to publish
| Metric | Target | Result |
|:--|:--|:--|
| Insert / match latency p50 | measure | |
| p99 | measure | |
| p99.9 | measure | |
| Heap allocations on hot path | **0** | |
| Simulated P&L vs inventory drawdown | chart | |

Benchmarks use Google Benchmark. Store raw output in `benchmarks/`, design notes and failure modes in `docs/`.

## Milestones
1. Data structures + single-threaded matching → 2. Tests + replay → 3. Benchmarks + perf profile → 4. Zero-allocation pass → 5. Quoting bot → 6. Write-up.
