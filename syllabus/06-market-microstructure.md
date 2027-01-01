# Markets, Trading, and Microstructure

The purpose of this syllabus is market literacy: understand what the traded instrument represents, how orders interact, what execution costs, and how risk can accumulate. This is education, not investment advice or a recommendation to trade.

## What is mandatory?

- **Everyone working on a financial product:** understand the instrument, units, data meanings, and risk assumptions used by your team.
- **Quant traders / execution / market-making:** order types, book mechanics, spread, liquidity, fill behavior, execution costs, inventory, and risk limits are core.
- **Quant research / systematic strategies:** market data quality, trading costs, chronological testing, benchmark choice, and backtest biases are core.
- **Bank strats:** learn the products and conventions on the target desk; derivatives and pricing mathematics may be core for that role.
- **Quant software / systems:** know the order/data lifecycle and failure modes for your system; trading strategy theory is not universally required.

Options volatility surfaces, venue-specific binary protocols, and advanced execution algorithms are specialization topics, not a universal beginner checklist.

## Prerequisites and order

Basic arithmetic, probability, and expected value are helpful. Learn instruments and contract units first; then orders/order books; then execution costs and liquidity; then risk and strategy evaluation. Study options pricing more deeply only for derivatives-focused roles.

## 1. Instruments and market conventions

- Equities, indices, ETFs, futures, forwards, options, and FX: what each contract represents.
- Contract specifications: multiplier, expiry, settlement, tick size, trading hours, and corporate actions.
- Long/short exposure, margin, collateral, leverage, and liquidation risk.
- Cash flows, discounting, compounding, present value, and basic no-arbitrage reasoning.
- Options payoff diagrams; calls and puts; intrinsic/time value; exercise and assignment.
- Black-Scholes assumptions, delta/gamma/vega/theta/rho, implied volatility, and volatility surfaces as a foundation for options-focused roles.

**Practice:** draw payoff diagrams; calculate P&L for a range of prices and scenarios; identify units and contract multipliers before computing risk.

## 2. Orders and order books

- Market, limit, stop, post-only, IOC, FOK, and cancel/replace order concepts; venue-specific semantics differ.
- Bid, ask, spread, midpoint, tick size, depth, and imbalance.
- Level 1 (best prices), Level 2 (aggregated depth), and Level 3 (individual order events) data.
- Price-time priority and other matching rules; auctions and trading halts.
- Add, modify, cancel, partial fill, and full fill events.
- Market-data sequence numbers, snapshots, incremental updates, gaps, and recovery.

**Practice:** hand-simulate orders against a small book; implement price-time priority in [Project 1](../projects/01-cpp-limit-order-book/README.md); test crossed markets, partial fills, cancels, and duplicate IDs.

## 3. Execution costs and liquidity

- Bid-ask spread, commissions, exchange fees/rebates, taxes where applicable, and funding.
- Slippage, market impact, queue position, adverse selection, and fill probability.
- Difference between decision price, arrival price, fill price, and benchmark price.
- Implementation shortfall and volume-weighted average price (VWAP) as measurements with limitations.
- Liquidity varies by instrument, time, venue, and market condition.

**Practice:** apply fees and a simple spread/slippage model to a toy strategy; explain how stronger assumptions change its result.

## 4. Trading strategy and risk

- Signal versus execution: a predictive signal does not specify a profitable fill.
- Inventory risk, exposure limits, concentration, leverage, and drawdown.
- Hedging, basis risk, correlation breakdown, and liquidity under stress.
- Expected value is not guaranteed profit; understand variance, tail outcomes, and risk of ruin.
- Position sizing is sensitive to model assumptions and estimation error.
- Backtest pitfalls: look-ahead, survivorship, selection, multiple testing, stale/revised data, overfitting, and unrealistic fills.
- Evaluation: benchmarks, chronological/walk-forward validation, turnover, costs, drawdown, and uncertainty.

Do not deploy live strategies or trade other people's capital based on this curriculum. Regulatory obligations depend on jurisdiction and activity.

## 5. Market participants and venues

- Exchanges, brokers, clearing houses, market makers, asset managers, banks, and regulators.
- Limit order books versus dealer/quote-driven markets; central limit order book basics.
- Auctions, continuous trading, settlement, clearing, and counterparty risk.
- Market data licensing and venue rules; technical access is not permission to trade or redistribute data.
- Electronic execution concepts: order routing, latency, market impact, and participation constraints.

## 6. Probability and trading decisions

- Expected value and conditional expectation.
- Bayesian updating and decisions when evidence is noisy.
- Properly distinguish independent repetitions from dependent outcomes.
- Risk-adjusted decisions, drawdown tolerance, and uncertainty in estimated probabilities.
- Mental math is useful for interviews and rapid estimates, but never a substitute for controls.

## Videos and reading

- [MIT OpenCourseWare finance courses](https://ocw.mit.edu/search/?q=finance) - choose introductory financial markets/derivatives material.
- [CME Group Education](https://www.cmegroup.com/education.html) - futures, options, and market mechanics.
- [Nasdaq Trader resources](https://www.nasdaqtrader.com/) - venue rules and market structure documents.
- [Market microstructure lectures - YouTube search](https://www.youtube.com/results?search_query=university+market+microstructure+limit+order+book+lecture)
- [Options and Greeks lectures - YouTube search](https://www.youtube.com/results?search_query=university+options+pricing+Black+Scholes+Greeks+lecture)
- Jane Street [public puzzles](https://www.janestreet.com/puzzles/) and [Figgie](https://www.janestreet.com/figgie/) can be used as optional reasoning games, not as substitutes for studying markets.

## Completion evidence

- Can explain an order's lifecycle and calculate basic fills in a small order book.
- Can identify major execution costs and state the assumptions in a simple simulator.
- Can describe at least three ways a backtest can mislead and test for them.
- Can explain an instrument's payoff, exposure, and principal risks at the level relevant to the target role.
- For market-facing roles, can distinguish a signal from an executable strategy and explain how costs/risk can change the result.
