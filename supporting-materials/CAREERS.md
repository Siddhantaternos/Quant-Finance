# Quant Finance Careers: Roles, Skills, and Employers

Use this guide to understand job families and turn real job descriptions into a personal skills checklist. A firm's title does not guarantee a particular day-to-day job; read the actual team and location posting.

> **Hiring changes.** The companies below are examples, not endorsements or confirmed vacancies. Role names, office locations, degrees, visa eligibility, and interview expectations change. Verify current details on each employer's official careers site.

## 1. Role guide

### Quantitative researcher

**Responsibilities**
- Form testable hypotheses about data, markets, prices, or risk.
- Clean and analyze data; build baselines and research prototypes.
- Test ideas using appropriate time splits, costs, and robustness checks.
- Explain uncertainty, limitations, and results to researchers and decision-makers.

**Skills to build**
- Probability, statistics, estimation, regression, and experimental design.
- Linear algebra, optimization, and time-series methods.
- Python for analysis: NumPy, pandas or Polars, SciPy, and visualization.
- Data quality, leakage prevention, reproducible experiments, and out-of-sample evaluation.
- Clear technical writing and the ability to question attractive but weak results.
- Research-heavy teams may prefer or require advanced quantitative study.

**Proof of skill:** reproducible analysis with a simple baseline, chronology-aware tests, realistic costs, and failure cases.

### Quantitative trader / market maker

**Responsibilities**
- Make pricing and execution decisions as markets and information change.
- Manage inventory, exposure, and risk limits.
- Evaluate decisions under uncertainty and learn from outcomes.
- Work with research and engineering teams to improve tools and strategies.

**Skills to build**
- Conditional probability, expected value, and decision theory.
- Fast arithmetic, approximation, and calm reasoning under time pressure.
- Relevant instruments, order types, market mechanics, and options basics.
- Risk discipline, clear communication, and honest review of mistakes.
- Programming and data analysis where the specific role requires them.

**Proof of skill:** a tested trading or quoting simulator with a clear explanation of assumptions, inventory behavior, and downside risk.

### Quantitative developer / trading software engineer

**Responsibilities**
- Build software for research, pricing, market data, order handling, analytics, or simulation.
- Translate trading and research needs into well-tested, maintainable components.
- Debug production or performance problems and explain design trade-offs.

**Skills to build**
- C++ or Python, selected to match the target team; modern C++ is common in performance-focused work.
- Data structures, algorithms, complexity analysis, and careful API design.
- Linux development, debugging, build systems, testing, and version control.
- Networking, concurrency, and databases at the depth required by the system.
- Code review, documentation, and performance measurement.

**Proof of skill:** tested software with documented design decisions, reproducible setup, and defensible benchmarks.

### Low-latency / performance engineer

**Responsibilities**
- Reduce and stabilize processing time from data arrival through application logic and transmission.
- Diagnose throughput, tail-latency, and hardware/software bottlenecks.
- Measure changes under controlled workloads and guard against regressions.

**Skills to build**
- Modern C++ and Linux internals.
- CPU pipelines, caches, virtual memory, NUMA, and data layout.
- Concurrency, atomics, memory ordering, and synchronization correctness.
- Networking, packet paths, profiling, and benchmark design.
- Statistical interpretation of p50/p99/p99.9 latency and reproducibility.
- FPGA/HDL, specialized NICs, and kernel-bypass tools only when relevant to the target role.

**Proof of skill:** a correctness-first benchmark that identifies the machine, compiler, workload, method, and latency percentiles.

### Bank quantitative strategist (“strats”)

**Responsibilities**
- Develop and support pricing, hedging, and risk models with trading and risk teams.
- Implement numerical methods and supporting analytics.
- Test model behavior, investigate edge cases, and document assumptions.

**Skills to build**
- Probability, calculus, linear algebra, and numerical methods.
- Derivatives, market conventions, and product-specific mathematics.
- C++ and/or Python, selected for the desk and codebase.
- Software testing, model validation, numerical stability, and documentation.
- Product and degree requirements vary by team and location.

**Proof of skill:** a small pricing/risk library with independently checked cases, convergence tests, and explicit assumptions.

### Quant machine-learning / research engineer

**Responsibilities**
- Build data, feature, model, and evaluation workflows for research teams.
- Help run experiments reproducibly and productionize suitable methods.
- Ensure that model comparisons and reported results are valid.

**Skills to build**
- Python, statistics, and machine learning fundamentals.
- Data engineering, SQL, and efficient handling of structured datasets.
- Train/validation design, leakage control, baselines, and model evaluation.
- Testing, reproducible experiments, and production software practices.
- Distributed computing and GPUs when required by the role.

**Proof of skill:** a reproducible pipeline that compares a simple baseline with a model and evaluates both honestly.

### Market-data / trading infrastructure engineer

**Responsibilities**
- Maintain dependable systems for market feeds, order flow, data storage, and monitoring.
- Design service boundaries and safe behavior during failures or overload.
- Support internal users and participate in operational ownership.

**Skills to build**
- C++, Java, Python, or Go according to the team.
- Linux, TCP/UDP networking, serialization, and service design.
- Databases, streaming, distributed systems, and fault tolerance.
- Testing, observability, security, and incident response.

**Proof of skill:** a service or data pipeline with explicit failure handling, metrics, tests, and operational notes.

### Quantitative risk / model validation

**Responsibilities**
- Assess model assumptions, implementation, limitations, and risk measures.
- Build analyses and controls for models or portfolios.
- Communicate findings and their potential impact independently.

**Skills to build**
- Statistics, probability, and numerical methods.
- Python and SQL for analysis and repeatable testing.
- Product or portfolio risk concepts relevant to the team.
- Independent test design, documentation, and clear communication.
- Responsibilities differ across firms, products, and regulators.

**Proof of skill:** a reproducible validation report with test cases, limitations, and an explanation of impact.

### FinTech / payments backend engineer

**Responsibilities**
- Build APIs and services for payments, ledgers, merchant or brokerage products, and reconciliation.
- Preserve correct financial state across retries, duplicate requests, and service failures.
- Monitor, debug, and improve production services.

**Skills to build**
- Strong software engineering in one production language.
- SQL, relational data modeling, transactions, and constraints.
- Idempotency, API design, distributed systems, and reliable messaging.
- Testing, security, observability, and incident response.
- Quant finance may not be required for this software engineering track.

**Proof of skill:** a ledger/payment service with atomic updates, idempotency, reconciliation tests, and operational metrics.

### Quick comparison

| Track | Math depth | Coding depth | Market depth | First priority |
|---|:---:|:---:|:---:|---|
| Research / ML | High | High (Python) | Medium–high | Statistics, research design, clean evaluation |
| Trading | Medium–high | Low–medium (role-dependent) | High | Probability, decision quality, product mechanics |
| Quant development | Medium | Very high (C++/Python) | Medium | DSA, Linux, systems, correctness |
| Bank quant / strats | High | High (C++/Python) | High (product-specific) | Math, numerical methods, derivatives |
| Backend / infrastructure | Low–medium | Very high | Low–medium | Software design, SQL, networking, reliability |

This table is a rough orientation, not a hiring rubric. Some quantitative trading teams require substantial coding; some research jobs require advanced degrees; some backend jobs have no finance component.

## 2. Employers and role families

The skills listed here are typical preparation areas based on the role families these organizations are known for. They are **not** a claim that every firm is hiring for every role now.

### Proprietary trading and market-making firms

| Employer | Role families to search → skill emphasis |
|---|---|
| [Jane Street](https://www.janestreet.com/join-jane-street/) | **Trader** → probability, expected value, fast reasoning, communication; **Software Engineer** → algorithms and systems; **Researcher** → statistics, programming, research reasoning. |
| [Citadel Securities](https://www.citadelsecurities.com/careers/) | **Researcher / Trader** → statistics, market reasoning, data analysis; **Software Engineer** → C++/Python, DSA, production systems; **FPGA / Hardware Engineer** → HDL, digital design, verification. |
| [Hudson River Trading](https://www.hudsonrivertrading.com/careers/) | **Algorithm Developer / Quant Researcher** → quantitative reasoning, coding, experiments; **Software Engineer** → C++/Python and systems; **Hardware Engineer** → digital logic and HDL. |
| [Optiver](https://optiver.com/working-at-optiver/career-opportunities/) | **Trader / Researcher** → probability, mental math, statistics; **Software / low-latency engineer** → C++, systems, performance; **ASIC / hardware engineer** → digital design and verification. |
| [IMC Trading](https://www.imc.com/us/careers/) | **Trader / Researcher** → probability, statistics, strategy evaluation; **Software Engineer** → C++/Python, systems; **ML / hardware roles** → role-specific model or digital-design depth. |
| [Tower Research Capital](https://tower-research.com/careers/) | **Trader / Researcher** → quantitative methods, experiments, data; **Core Software Engineer** → C++, Linux, performance; **FPGA Engineer** → HDL, verification. |
| [DRW](https://drw.com/work-at-drw/listings/) | **Trader / Researcher** → markets, probability, analysis; **Software Engineer** → C++/Python, algorithms, trading systems. |
| [Jump Trading](https://www.jumptrading.com/careers/) | **Trader / Researcher** → probability, quantitative analysis; **Software / low-latency engineer** → C++, Linux, networking; some hardware roles require FPGA skills. |
| [XTX Markets](https://www.xtxmarkets.com/careers/) | **Researcher / Trader** → statistics, programming, market knowledge; **Software Engineer** → production, data, and performance engineering. |

### India-focused trading firms

| Employer | Role families to search → skill emphasis |
|---|---|
| [Graviton Research Capital](https://www.gravitontrading.com/) | **Research / Trading** → statistics, programming, market reasoning; **Trading Systems Engineer** → C++/Python, Linux, DSA, performance. |
| [AlphaGrep](https://www.alphagrep.com/) | **Research / Trading** → data, statistics, programming, strategy evaluation; **Technology Engineer** → systems and production-quality software. |
| [Quadeye](https://www.quadeye.com/) | **Research / Trading** → probability, statistics, coding; **Software / Infrastructure Engineer** → C++/Python, systems, data engineering. |
| [NK Securities Research](https://www.nksecurities.com/) | **Research / Trading** → mathematical reasoning, data analysis, programming; **Technology roles** → software and trading-system skills from the specific listing. |

### Banks and financial technology

| Employer | Role families to search → skill emphasis |
|---|---|
| [Goldman Sachs](https://www.goldmansachs.com/careers/) | **Strats / Quant Strategist** → derivatives, mathematics, numerical methods, C++/Python; **Quant Engineering** → software and data; **Model Risk** → statistics and validation. |
| [JPMorganChase](https://careers.jpmorgan.com/) | **Quant Research / Strats** → probability, derivatives, numerics; **Markets Technology** → software, C++/Java/Python, systems; **Risk Analytics** → validation and data. |
| [Stripe](https://stripe.com/jobs) | **Backend / Payments Engineer** → APIs, SQL, distributed systems, ledgers, idempotency, reliability; **Data / ML roles** → statistics, Python, data engineering, evaluation. |
| [Revolut](https://www.revolut.com/careers/) | **Backend / Payments / Platform Engineer** → production software, APIs, databases, distributed systems; **Data Scientist / Analyst** → statistics, SQL, Python, product or risk analytics. |

## 3. Turn this into a job-search plan

1. Pick one primary role family and one adjacent option at most.
2. Save 10–15 official job descriptions at your level and in locations where you can work.
3. Make a skill matrix: repeated requirements, current evidence, and the next gap to close.
4. Build projects that directly demonstrate the repeated requirements; do not pad a portfolio with unfinished demos.
5. Practice the interview format for that role: coding, probability, research critique, systems design, market reasoning, or a mixture.
6. Track applications and outcomes in [`outreach-pipeline.md`](logs/outreach-pipeline.md), and update your plan from evidence.

**Hiring cycles differ.** Student recruiting can begin well before the internship date; experienced roles can open throughout the year. Apply when eligible rather than waiting for every syllabus topic to be complete.

## Related reading

- [Start here: repository README](../README.md)
- [12-month study sequence](ROADMAP.md)
- [Detailed mathematics syllabus](../syllabus/03-quant-math.md)
- [Detailed programming and systems syllabi](../syllabus/01-cpp-low-latency.md) and [computer systems syllabus](../syllabus/07-computer-systems.md)
- [Market and trading syllabus](../syllabus/06-market-microstructure.md)
