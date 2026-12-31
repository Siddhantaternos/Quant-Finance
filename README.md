# Quant & Systems Engineering — 2027 Execution Plan

> Building a **systems-first engineering and quantitative profile** in public, to land roles in **Quant Development, Low-Latency / HFT Systems, Quant Research / ML, or FinTech Backend Engineering** — and eventually compound capital and real desk experience into my own firm.

**Status:** 🟢 Day 1 starts **1 Jan 2027** · **Streak:** 0 days · **Last update:** _fill weekly_

---

## The one rule

> **Zero-AI for all foundational coding and algorithm drills.** Blank file first. Log every mistake, latency number and failure mode.

AI is allowed for explanations *after* I have attempted something, and for tooling around the work. It is never allowed to write the solution I am supposed to learn from.

---

## Targets

| Target role | Target firms | What gets evaluated |
|:--|:--|:--|
| **Quant Developer (HFT / Prop)** | Jane Street, Citadel Securities, HRT, Optiver, IMC, Tower Research, Graviton, Quadeye, AlphaGrep, NK Securities | Modern C++, OS / hardware architecture, concurrency, DSA, probability |
| **Quant Engineer / ML (FinTech)** | Goldman Sachs Strats, JPMorgan, Two Sigma | Python, statistics, linear algebra, ML, time series, DSA |
| **FinTech Backend SDE** | Stripe, Revolut, high-scale trading / payments platforms | DSA, backend engineering, networking, SQL, system design |

**Hubs:** London · Singapore · Amsterdam · Dubai · New York · Hong Kong · Gurgaon · Bangalore · Mumbai
**Note on Jane Street:** no India office, so international visa sponsorship is required. I prioritise **C++ + Python + Math** across all parallel prop / quant targets rather than specialising early in OCaml alone.

---

## The four stages

```
STAGE 0            STAGE 1             STAGE 2                 STAGE 3
Foundations   ──►  Core Depth     ──►  Proof of Work      ──►  Career + Long Game
habit, C++ core    memory, lock-free   ship flagship projects   join a top firm (3–5 yrs)
Python drills      DSA patterns        mocks, apply + refer     personal prop trading
probability        LA, stats, micro-   mistake-log sweeps       PMS / AIF if managing
mental math        structure, options                           external capital
```

| Stage | Focus | Exit criteria | Status |
|:--|:--|:--|:--:|
| **0 — Foundations** | Daily habit locked · C++ core + STL (`unique_ptr` + 5 containers) · 10 zero-AI Python scripts · probability basics + 10 min/day mental math · Stat 110 started | All boxes below ticked | ⬜ |
| **1 — Core depth** | AoS vs SoA benchmark · lock-free SPSC ring buffer · DSA patterns (arrays → graphs) · linear algebra + statistics derivations · microstructure + options basics | Ring buffer benchmarked, 60+ DSA problems logged | ⬜ |
| **2 — Proof of work** | Ship **C++ LOB + quoting bot** and **realistic backtester** · DP + mistake-log sweeps · weekly timed mocks · apply widely + referrals | Both flagship projects published with benchmarks | ⬜ |
| **3 — Career** | Join a top prop / quant / FinTech firm → build capital, desk intuition, risk discipline (3–5 yrs) → systematic personal prop trading → SEBI-compliant PMS / AIF only if managing external capital | Offer accepted | ⬜ |

---

## Progress tracker (update every Sunday)

### Stage 0 checklist
- [ ] Daily habit locked (7-day streak)
- [ ] Custom `unique_ptr<T>` from a blank file → [`drills/cpp`](drills/cpp)
- [ ] Reimplement key operations of 5 STL containers
- [ ] 10 zero-AI Python scripts → [`drills/python`](drills/python) (`0 / 10`)
- [ ] Probability basics + Stat 110 kickoff
- [ ] 10 min/day mental math for 14 days straight

### Stage 1 checklist
- [ ] AoS vs SoA benchmark published
- [ ] Lock-free SPSC ring buffer built + benchmarked
- [ ] One-page latency cheat sheet verified by own benchmarks → [`logs/latency-numbers.md`](logs/latency-numbers.md)
- [ ] DSA patterns through Graphs
- [ ] Linear algebra problem sets (2/week) running
- [ ] Order book Level 1–3 + options basics written up

### Stage 2 checklist
- [ ] **Project 1:** C++ Limit Order Book + Quoting Bot → [`projects/01-cpp-limit-order-book`](projects/01-cpp-limit-order-book)
- [ ] **Project 2:** Realistic Trading Backtester → [`projects/02-realistic-backtester`](projects/02-realistic-backtester)
- [ ] Harden Financial Data Engine + Spark Sentiment pipeline → [`projects/03-harden-existing`](projects/03-harden-existing)
- [ ] DP sweep + full mistake-log re-solves
- [ ] 12 timed mock interviews
- [ ] First 10 targeted outreach messages → [`logs/outreach-pipeline.md`](logs/outreach-pipeline.md)

### DSA counter (target 78 problems)
| # | Pattern | Target | Done |
|:-:|:--|:-:|:-:|
| 1 | Arrays + Hashing | 10 | 0 |
| 2 | Two Pointers | 8 | 0 |
| 3 | Sliding Window | 8 | 0 |
| 4 | Binary Search | 8 | 0 |
| 5 | Stack / Monotonic Stack | 6 | 0 |
| 6 | Trees / BST | 10 | 0 |
| 7 | Heap / Priority Queue | 6 | 0 |
| 8 | Graphs (BFS, DFS, Dijkstra) | 10 | 0 |
| 9 | Dynamic Programming (1D, 2D) | 12 | 0 |

---

## Daily floor ("never hit zero")

| Block | Time | What |
|:--|:-:|:--|
| Math | 1 h | Probability theory / puzzles + 10-min timed mental math |
| Code | 1 h | Zero-AI DSA or C++ systems coding from a blank file |
| Domain | 30 min | Market microstructure, system design or project spec work |

**Weekly:** 1 timed mock interview (explain reasoning live) · 2 timed 30-min probability sets · 1 derivation from memory · Sunday review (copy [`logs/weekly/_TEMPLATE.md`](logs/weekly/_TEMPLATE.md)).

---

## Flagship projects

| # | Project | Headline metrics I will publish |
|:-:|:--|:--|
| 1 | **C++ Limit Order Book + Quoting Bot** | Insert / match latency p50 / p99 / p99.9 · heap allocations on hot path (target **0**) · simulated P&L vs inventory drawdown |
| 2 | **Realistic Trading Backtester** | Sharpe · max drawdown · turnover · equity curve · failure-case breakdown (fees, STT, slippage, no look-ahead) |
| 3 | **Hardened existing assets** | Before / after throughput, architecture docs, reproducible runs, bottleneck explanations |

Optional extensions once 1 and 2 are solid: Black–Scholes + Greeks + hedging simulator, or ETF-vs-basket arbitrage spread tracker.

---

## Repo map

```
quant-systems-2027/
├── README.md                 ← you are here (public roadmap + tracker)
├── ROADMAP.md                ← stage-by-stage plan, week template, resources
├── syllabus/                 ← detailed syllabus per skill area (A–F)
├── drills/                   ← zero-AI blank-file work (cpp / python / dsa)
├── projects/                 ← flagship projects, each with benchmarks + docs
├── logs/                     ← mistake logs, outreach pipeline, daily + weekly notes
└── .github/                  ← PR + issue templates
```

---

## Follow along

- ⭐ **Star / watch** this repo. Progress is committed daily.
- 📝 Weekly review lands in [`logs/weekly`](logs/weekly) every Sunday.
- 💬 Spot an error in my maths or benchmarks? Open an issue using the template. Corrections are welcome and will be logged.
- 🔁 Reuse anything here. It is MIT-licensed.

## Honest disclaimers

- This is a learning log, not financial advice. Nothing here is a trading recommendation.
- Any backtest result is a simulation and does not guarantee live performance.
- Firms, locations and requirements change. Check each firm's careers page before acting.
