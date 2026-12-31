# Quant Finance & Quant Systems: a practical 2027 career guide

> A public, evolving study plan for learning quantitative finance and preparing for quantitative research, trading, engineering, and financial-technology roles. It combines fundamentals, deliberate practice, portfolio projects, and a realistic job-search process.

**Start date:** 1 January 2027 · **Plan horizon:** 12 months, adjustable · **Progress:** update the checklists and logs as work is completed.

> **Scope note:** This is a learning roadmap, not a promise of employment or a list of confirmed vacancies. Role names, hiring locations, eligibility, and required skills vary by team and change frequently. The company section describes recurring role families; check the linked career sites for current openings and exact requirements. This is not financial, investment, or legal advice.

## Start here

1. **Understand the field:** read [What is quantitative finance?](#what-is-quantitative-finance).
2. **Choose a direction:** compare the [role guide](#roles-responsibilities-and-skills) and [career tracks](#choose-a-primary-track).
3. **Make a plan:** follow the [12-month roadmap](#a-practical-12-month-roadmap-for-2027), adjusting it to your current skills and available time.
4. **Build evidence:** pick one [portfolio project](#projects-in-this-repository) and use the repository's [syllabus, drills, and logs](#repository-guide).

### On this page

- [Quant finance in brief](#what-is-quantitative-finance)
- [Roles and skills](#roles-responsibilities-and-skills)
- [Choose a career track](#choose-a-primary-track)
- [Companies and role families](#companies-and-recurring-role-families)
- [12-month roadmap](#a-practical-12-month-roadmap-for-2027)
- [Skills checklist](#skills-checklist-what-to-master-and-how-to-prove-it)
- [Weekly routine](#sustainable-weekly-routine)
- [Projects](#projects-in-this-repository)
- [Repository map](#repository-guide)
- [Community and sources](#progress-and-community)

## What is quantitative finance?

Quantitative finance applies mathematics, statistics, computing, and economic reasoning to financial problems. Depending on the team, that can mean estimating asset prices and risk, researching signals, making trading decisions, executing orders, or building the data and software systems that support those activities.

It is a broad field, not a single job. A quantitative researcher may study data and test hypotheses; a trader may make decisions under uncertainty; a software engineer may build reliable, fast trading infrastructure; and a bank quantitative strategist may implement and validate pricing or risk models. Many jobs combine these responsibilities, but their interview processes and day-to-day work can differ substantially.

### Common areas

- **Systematic investing and research:** formulate hypotheses, analyze data, estimate risk, and test whether a strategy is robust out of sample.
- **Market making and proprietary trading:** quote prices, manage inventory and risk, and compete to execute trades across instruments and venues.
- **Electronic execution:** design algorithms and infrastructure that route and execute orders while managing cost and market impact.
- **Bank quantitative finance:** price and hedge financial products, measure risk, and develop models and tools used by trading, risk, and treasury teams.
- **Financial technology:** build payments, brokerage, market-data, portfolio, and risk platforms; many such roles are software engineering rather than “quant” roles.

## Roles, responsibilities, and skills

The table describes representative work and preparation—not universal job specifications. The required depth depends on seniority, asset class, firm, geography, and whether a role is research-, trading-, or engineering-led.

| Role | What the work usually involves | Skills to build |
|---|---|---|
| **Quantitative researcher** | Investigate market behavior; form and test hypotheses; build signals or pricing/risk models; evaluate whether results survive costs, changing regimes, and out-of-sample data. | Probability and statistics; linear algebra; optimization; econometrics and time series; Python (NumPy, pandas/Polars, SciPy, scikit-learn/PyTorch as relevant); data cleaning; experimental design; leakage-aware validation; clear research writing. Some research-heavy positions prefer or require advanced study in a quantitative field. |
| **Quantitative trader / market maker** | Make pricing and trading decisions, manage inventory and exposure, respond to market conditions, and work with researchers and engineers to improve a strategy. | Probability, expected value, conditional reasoning, fast arithmetic, decision-making under uncertainty, options and market mechanics for the relevant desk, risk discipline, communication, and often Python or another programming language. Interview styles vary: some emphasize puzzles and live reasoning, others market knowledge or coding. |
| **Quantitative developer / trading software engineer** | Turn research and trading requirements into tested software: pricing libraries, market-data processing, order gateways, simulations, analytics, or production tools. | Modern C++ or Python (depending on team); algorithms and data structures; Linux; debugging and testing; API and data design; concurrency where relevant; networking; databases; performance measurement; code review and communication. |
| **Low-latency / performance engineer** | Reduce and stabilize the time taken to process market data or orders; investigate tail latency and throughput across the application, operating system, network, and hardware. | C++ and Linux; CPU/cache/memory behavior; profiling and benchmarking; concurrency and memory models; networking and packet processing; careful measurement and statistics; system observability. FPGA/Verilog, kernel bypass, or specialized NIC experience may be useful for particular jobs, not universal prerequisites. |
| **Quantitative strategist (bank “strats”)** | Work with trading and risk teams to develop, implement, test, and explain pricing, hedging, or risk models and supporting analytics. | Probability; calculus and linear algebra; numerical methods; derivatives and market conventions; C++/Python; software quality; model testing, validation, and documentation. Product-specific knowledge and degree expectations differ by desk. |
| **Quantitative machine-learning / research engineer** | Develop data, feature, model, and evaluation workflows that help research teams run experiments and deploy appropriate models. | Strong Python; statistics and machine learning; data engineering; SQL; reproducible experiments; distributed computing or GPUs when needed; software testing and productionization. ML is not a substitute for sound baselines, leakage control, or domain reasoning. |
| **Trading / market-data infrastructure engineer** | Build dependable market-data, execution, storage, and monitoring systems used by trading and research teams. | C++/Java/Python/Go according to the team; Linux; networking; databases and streaming; distributed systems; fault tolerance; observability; testing; security and operational ownership. |
| **Quantitative risk / model validation analyst or developer** | Independently assess model assumptions, implementation, limitations, and risk measures; build analyses and controls for model or portfolio risk. | Probability and statistics; numerical methods; Python/SQL; derivatives or portfolio risk as relevant; independent testing; documentation; careful communication. Role titles and independence requirements vary across banks and regulators. |
| **FinTech / payments backend engineer** | Build APIs and services for money movement, ledgers, merchant or brokerage products, reconciliation, and customer-facing financial workflows. | Strong software engineering; one production language; SQL and data modeling; transactions and idempotency; distributed systems; APIs; testing; security; observability; reliable incident response. Quantitative finance may be optional. |

### Choose a primary track

After an initial fundamentals period, choose **one primary track** and at most one adjacent track. Trying to master research, trading, low-latency systems, and general backend engineering at once usually spreads preparation too thin.

| Track | Prioritize first | A useful proof-of-work project |
|---|---|---|
| **Quant developer / low latency** | C++ → DSA → Linux/OS → concurrency/networking → profiling → market mechanics | Tested limit order book, deterministic replay, and reproducible latency benchmarks |
| **Quant research / ML** | Probability/statistics → Python/data analysis → experimental design → time series/ML → finance domain | Research notebook or package with clean data, baselines, out-of-sample tests, costs, and limitations |
| **Quant trader** | Probability/expected value → mental arithmetic → market and options mechanics → decision process → enough coding to analyze data | Small, transparent market-making or execution simulator with inventory/risk analysis |
| **Bank quant / strats** | Calculus/linear algebra/probability → derivatives → numerical methods → C++/Python → testing/model validation | Pricing and risk library with independent tests, convergence checks, and documented assumptions |
| **FinTech backend** | DSA → one backend language → SQL/transactions → APIs/distributed systems → testing/operations | Ledger or payments-style service with idempotency, reconciliation, tests, and operational metrics |

## Companies and recurring role families

These are examples of organizations with trading, quantitative, engineering, banking, or financial-technology teams. The role labels below are **role families to search for**, not confirmation of current openings at every office. A company can use a different title for similar work. Follow each link, filter by location and level, and read the actual job description before applying.

### Trading firms and market makers

| Company | Example roles → skill emphasis |
|---|---|
| [Jane Street](https://www.janestreet.com/join-jane-street/) | **Quantitative Trader** → probability, expected value, fast reasoning, communication, markets; **Software Engineer** → programming, algorithms, systems, code quality; **Quantitative Researcher** → statistics, programming, research reasoning. Team and office requirements differ. |
| [Citadel Securities](https://www.citadelsecurities.com/careers/) | **Quantitative Researcher / Trader** → statistics, data analysis, market intuition, decision-making; **Software Engineer** → C++/Python, DSA, distributed or performance systems; **FPGA / hardware engineer** → digital design, HDL, verification, hardware performance. |
| [Hudson River Trading (HRT)](https://www.hudsonrivertrading.com/careers/) | **Algorithm Developer / Quant Researcher** → quantitative reasoning, coding, data and experiment design; **Software Engineer** → C++/Python, algorithms, systems; **Hardware / FPGA Engineer** → digital logic, HDL, hardware-aware optimization. Check the listing for the exact team. |
| [Optiver](https://optiver.com/working-at-optiver/career-opportunities/) | **Trader / Quantitative Researcher** → probability, mental math, statistics, market reasoning; **Software / low-latency engineer** → C++, systems, performance, networking; **Hardware/ASIC engineer** → digital design, verification, hardware implementation. |
| [IMC Trading](https://www.imc.com/us/careers/) | **Trader / Quantitative Researcher** → probability, statistics, strategy evaluation; **Software Engineer** → modern C++, Python, systems; **Machine-learning / hardware roles** → ML or digital-design depth as specified by the team. |
| [Tower Research Capital](https://tower-research.com/careers/) | **Quantitative Trader / Researcher** → data analysis, quantitative methods, experiments; **Core Software Engineer** → C++, Linux, distributed/performance systems; **FPGA engineer** → HDL, digital logic, verification. |
| [Two Sigma](https://www.twosigma.com/careers/) | **Quantitative Researcher** → statistics, scientific research, programming; **Software / Data Engineer** → Python/Java/C++, data platforms, distributed systems; **ML / research engineering** → modeling, evaluation, scalable data and production workflows. |
| [DRW](https://drw.com/work-at-drw/listings/) | **Trader / Quantitative Researcher** → market reasoning, probability, data analysis; **Software Engineer** → C++/Python, DSA, trading systems; requirements depend on asset class and team. |
| [Jump Trading](https://www.jumptrading.com/careers/) | **Trader / Researcher** → quantitative analysis, probability, strategy testing; **Software / low-latency engineer** → C++, Linux, networking, performance; hardware-focused roles may require FPGA expertise. |
| [XTX Markets](https://www.xtxmarkets.com/careers/) | **Quantitative Researcher / Trader** → statistics, programming, market knowledge; **Software Engineer** → production systems, data and performance engineering. Check current role descriptions for specialization. |

### India-focused trading firms

| Company | Example roles → skill emphasis |
|---|---|
| [Graviton Research Capital](https://www.gravitontrading.com/) | **Quantitative Research / Trading** → statistics, programming, market reasoning; **Trading Systems / Software Engineering** → C++/Python, Linux, DSA, performance. Confirm role names and locations on the firm’s current hiring pages. |
| [AlphaGrep](https://www.alphagrep.com/) | **Quantitative Research / Trading** → data analysis, statistics, programming, strategy evaluation; **Technology / Software Engineering** → programming, systems, production quality. Check current hiring details. |
| [Quadeye](https://www.quadeye.com/) | **Quantitative Research / Trading** → probability, statistics, coding, market reasoning; **Software / Infrastructure Engineering** → C++/Python, systems and data engineering. Check current hiring details. |
| [NK Securities Research](https://www.nksecurities.com/) | **Quantitative Research / Trading** → mathematical reasoning, data analysis, programming; **Technology roles** → software and trading-system skills from the specific listing. Verify the current role and office. |

### Banks and financial-technology companies

| Company | Example roles → skill emphasis |
|---|---|
| [Goldman Sachs](https://www.goldmansachs.com/careers/) | **Strats / Quantitative Strategist** → derivatives, mathematics, numerical methods, C++/Python; **Quantitative Engineering / Software Engineering** → programming, systems, data; **Model Risk / Quant Risk** → statistics, model assessment, documentation. Search by division, level, and location. |
| [JPMorganChase](https://careers.jpmorgan.com/) | **Quantitative Research / Strats** → probability, derivatives, numerical methods; **Quantitative Developer / Markets Technology** → software engineering, C++/Java/Python, systems; **Model Risk / Risk Analytics** → statistical validation, coding, communication. |
| [Stripe](https://stripe.com/jobs) | **Backend / Payments Engineer** → APIs, SQL, distributed systems, ledgers, idempotency, reliability; **Data / ML roles** → statistics, Python, data engineering, evaluation. Most roles are engineering or data roles rather than trading quant positions. |
| [Revolut](https://www.revolut.com/careers/) | **Backend / Payments / Platform Engineer** → production software, APIs, databases, distributed systems; **Data Scientist / Analyst** → statistics, SQL, Python, product or risk analytics. Verify the job’s domain and office. |

### How to use this list

1. Pick a role family before picking a company.
2. Save 10–15 real job descriptions that match your level and permitted locations.
3. Make a skill matrix from the repeated requirements; prioritize evidence of those skills over collecting more company names.
4. Re-check each company’s official careers page before applying. Open roles, location eligibility, interview format, and visa sponsorship can change.

## A practical 12-month roadmap for 2027

This sequence assumes a learner who wants a structured start; it is **not** a guarantee that 12 months is enough for placement. Adjust the pace to your existing math, programming, degree, and available study time. Keep applying to internships or early-career roles as soon as you meet their requirements—some recruiting cycles begin many months ahead.

### Weeks 1–2: baseline and choose a direction

- Choose a primary track from the table above, then identify 10 current job descriptions in that track and note repeated requirements.
- Take a baseline: solve a few timed DSA problems, write a small Python script, implement a small C++ program if targeting systems, and review probability/algebra fundamentals. Record what you can do unaided.
- Set up Git, a compiler/interpreter, a test runner, Linux command-line access, and a weekly review habit.
- Use the daily log and select a sustainable schedule. If you have less time, reduce volume rather than skipping sleep, coursework, or work obligations.

### Months 1–2: build foundations

- **Programming:** Python fundamentals and testing; if targeting quant development, learn modern C++ (RAII, ownership, value semantics, STL, templates, debugging).
- **DSA:** arrays, hashing, two pointers, sliding windows, binary search, stacks, trees, heaps, graphs, and introductory dynamic programming. Explain complexity and write solutions from a blank file.
- **Math:** counting, conditional probability, Bayes’ rule, expectation, variance, common distributions, vectors, matrices, derivatives, and basic statistics.
- **Proof:** complete small scripts and container/algorithm drills. Track mistakes and re-solve them after a delay.
- **Exit evidence:** a set of independently solved problems, tested small programs, and written explanations of mistakes—not only a problem count.

### Months 3–4: strengthen the track fundamentals

- **All tracks:** deepen probability/statistics, linear algebra, DSA, Git, testing, and written/verbal technical explanations.
- **Quant development:** Linux processes/threads, memory layout, caches, profiling, concurrency, networking, and C++ performance measurement. Learn synchronization correctness before optimizing.
- **Research / ML:** NumPy, pandas or Polars, SQL, exploratory data analysis, regression, time-series basics, baselines, train/test design, and leakage-aware validation.
- **Trading:** expected value, conditional decisions, options basics where relevant, order-book mechanics, inventory, and risk controls; practice explaining a decision and its downside.
- **Bank quant:** calculus, numerical linear algebra, derivatives conventions, basic pricing, Greeks, and model testing.
- **Exit evidence:** short reproducible exercises and a one-page explanation of what each result does—and does not—show.

### Months 5–7: build the first serious project

Choose **one** flagship aligned with the role:

- **Systems:** implement a deterministic, single-threaded limit order book with price-time priority, order cancellation, replayable input, unit tests, and documented benchmark methodology. Add a simple inventory-aware quoting simulation only after matching behavior is correct.
- **Research:** create a research pipeline with a documented data source, reproducible cleaning, simple baselines, chronological or walk-forward validation, transaction-cost assumptions, and an honest failure analysis.
- **Bank quant:** implement a basic instrument pricer and risk calculations with independently computed test cases, numerical convergence checks, and explicit assumptions.
- **FinTech backend:** build a small ledger/payment-style service with transactional updates, idempotent requests, reconciliation, tests, and basic monitoring.

Keep scope small enough to finish. Publish the code, tests, instructions, and limitations. Do not claim a simulated result predicts live profit.

### Months 8–9: validate, profile, and explain

- Add edge-case tests, deterministic runs, documentation, and reproducible setup instructions.
- Measure before optimizing. For performance claims, document hardware, compiler/runtime, input, warm-up, repetitions, and percentiles.
- For any strategy analysis, include fees, spread/slippage assumptions, chronological validation, benchmark comparisons, drawdowns, and failure cases.
- Ask a peer to review the design; fix issues and record what changed.
- Start the second project only if the first is complete enough to demonstrate.

### Months 10–12: interview and job-search execution

- Build a role-specific resume that connects each required skill to a concrete project, coursework, or work example. Never exaggerate performance or claim work you did not do.
- Practice timed coding, probability/statistics questions, systems design for engineering tracks, and market/product questions where relevant. Explain trade-offs aloud.
- Apply to internships, graduate programs, and entry-level roles for which you meet the stated criteria; track deadlines and locations. Use referrals respectfully and tailor outreach.
- Review outcomes weekly. If screens repeatedly expose a gap, update the plan toward that gap rather than blindly adding more projects.
- Keep learning during the search; hiring timelines and outcomes are not under your control.

## Skills checklist: what to master and how to prove it

| Skill | Practical target | Evidence |
|---|---|---|
| **DSA and problem solving** | Recognize common patterns; reason about correctness, time, and space; implement without relying on hints. | Timed solutions, tests, and a mistake log with spaced re-solves. |
| **Probability and statistics** | Derive conditional probabilities and expectations; understand estimation, uncertainty, regression, and evaluation pitfalls. | Closed-book derivations and solved problems with assumptions stated. |
| **Programming** | Be fluent in Python for analysis and tooling; add modern C++ depth for systems roles; write readable, tested code. | Small, finished projects with tests, reproducible setup, and clear documentation. |
| **Systems** | For systems work, understand Linux, memory, processes/threads, synchronization, networking, and performance measurement. | Profiled code and benchmark reports that explain methodology and limitations. |
| **Data and research quality** | Clean data carefully; build baselines; prevent leakage; validate chronologically; include costs and uncertainty. | Reproducible analyses with out-of-sample evaluation and failure analysis. |
| **Markets and risk** | Learn the relevant instruments, order types, market mechanics, transaction costs, inventory, and risk limits. | A tested simulator or written analysis that makes assumptions explicit. |
| **Engineering practice** | Use Git, tests, debugging, SQL as relevant, code review, and clear operational/documentation habits. | Repository with understandable commits, tests, setup instructions, and issue notes. |
| **Communication** | Explain reasoning, uncertainty, trade-offs, and mistakes to technical and non-technical audiences. | Project write-ups, mock interviews, and concise research notes. |

## Sustainable weekly routine

This guide suggests roughly two to three focused hours on a study day. Treat that as an example, not a requirement; consistency and focused practice matter more than an unsustainable schedule.

| Work block | Example | Weekly output |
|---|---|---|
| Math / reasoning | 45–60 minutes of probability, statistics, or linear algebra; short mental arithmetic practice if useful. | Two timed problem sets and one derivation from memory. |
| Coding | 60–90 minutes of DSA or track-specific implementation, beginning without AI-written solutions. | A few well-understood problems or a reviewed project increment. |
| Domain / project | 30–60 minutes of market mechanics, system design, reading, or project documentation. | One small, demonstrable improvement. |
| Review | One weekly review; schedule re-solves at roughly 3 and 14 days. | Update trackers, identify one gap, and set next week’s goals. |

AI tools can help explain concepts, review code, or suggest tests **after** you have attempted the work. Follow any interview, course, or employer rules; do not present generated work as your own learning or authorship.

## Projects in this repository

| Project | Purpose | Evidence to publish |
|---|---|---|
| [C++ Limit Order Book](projects/01-cpp-limit-order-book/README.md) | Practice matching-engine correctness, data structures, and performance engineering. | Unit tests, deterministic replay, benchmark method and p50/p99/p99.9 results, allocation/profile notes, limitations. |
| [Realistic Trading Backtester](projects/02-realistic-backtester/README.md) | Practice event-driven research without look-ahead and with explicit trading frictions. | Tests, fees and slippage assumptions, chronological validation, metrics, and failure analysis. |
| [Harden Existing Assets](projects/03-harden-existing/README.md) | Improve existing systems or data pipelines through reproducibility and measurement. | Before/after measurements, architecture notes, reproducible runs, and bottleneck explanations. |

Optional later projects: options pricing and hedging simulation, ETF-versus-basket spread analysis, market-data pipeline, or execution-cost model.

## Repository guide

| Path | What it contains |
|---|---|
| [ROADMAP.md](ROADMAP.md) | Stage gates and a sample weekly schedule |
| [syllabus/](syllabus/) | Topic-by-topic study plans for C++, DSA, math, Python, backend, and market structure |
| [drills/](drills/) | Blank-file exercises for C++, DSA, and Python |
| [projects/](projects/) | Project specifications and places for code, tests, reports, and documentation |
| [logs/](logs/) | DSA/math mistakes, measurement notes, outreach tracking, and daily/weekly templates |
| [.github/](.github/) | Contribution template |

## Progress and community

- Update the relevant checklist and weekly review as you complete work; keep planned work distinct from finished work.
- Use issues or pull requests to suggest corrections, resources, or improvements. Be specific and include evidence where appropriate.
- If you use this guide, adapt it to your background and local hiring market; do not treat the timeline or company list as a placement guarantee.

## Sources and keeping this guide current

The company list links to official career pages where available; review those pages and the exact job description at application time. Examples of role families reflect common industry hiring patterns, not a live vacancy scrape or an endorsement by any listed company. **Last reviewed: 31 December 2026.** Please open a pull request if an official link changes or role terminology becomes outdated.

## License

The pre-existing repository content is under the [Apache License 2.0](LICENSE). The imported 2027 learning-plan materials retain their original [MIT license](LICENSE-MIT). Refer to the applicable license file for the material you reuse.
