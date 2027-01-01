# Syllabus: Learning Order and Mastery Requirements

This is the curriculum map. Follow the order below for prerequisites, but do **not** treat every advanced topic as mandatory for every quant job. "Quant" includes research, trading, bank strats, software, hardware, and risk roles; their requirements differ.

## What every aspiring quant should master

These are shared foundations at role-appropriate depth:

1. **Quantitative reasoning:** algebra, functions, ratios, probability, expected value, and the ability to reason about uncertainty.
2. **Statistics literacy:** distributions, averages/variance, sampling uncertainty, correlation versus causation, and the limits of evidence.
3. **Logical problem solving:** clarify inputs/outputs, break tasks into steps, trace examples, test edge cases, and explain reasoning.
4. **Computing literacy:** use one language relevant to your role, write/debug small programs, understand data structures and complexity, and use Git/tests.
5. **Financial context:** understand the instruments, data, and risks relevant to your chosen desk; never treat a backtest or model as guaranteed profit.
6. **Communication and integrity:** state assumptions, reproduce results, explain limitations, and distinguish your own work from borrowed or generated work.

These shared foundations do not mean every quant needs advanced C++, stochastic calculus, FPGA design, distributed databases, or machine learning. Those are **track requirements**, not universal prerequisites.

## Prerequisite sequence

```mermaid
flowchart TD
    A[Stage 0: arithmetic, algebra, logic, basic coding] --> B[Stage 1: core programming + probability]
    B --> C[Stage 2: linear algebra + statistics + DSA]
    C --> D[Stage 3: market and data foundations]
    D --> E[Research: Python, time series, validation]
    D --> F[Quant Dev: C++, then computer systems]
    D --> G[Backend: SQL, then services and distributed systems]
    E --> H[Stage 4: role-specific advanced topics]
    F --> H
    G --> H
```

The numbered stages below are the learning order; the syllabus filenames retain their original IDs for stable links. Independent subjects can be studied in parallel after prerequisites. This is a dependency guide, not a calendar deadline.

## Course order

| Step | Course | Prerequisites | What must be mastered here before moving on |
|---:|---|---|---|
| 0 | [Logical and technical thinking](00-logical-and-technical-thinking.md) | None | Break down new tasks, trace state, test edge cases, and debug from evidence |
| 0A | [Beginner logic and coding foundations](../supporting-materials/drills/dsa/FOUNDATIONS.md) | None | Trace values; express steps; use conditions, loops, functions, and simple lists; test small cases |
| 1A | [Quantitative mathematics](03-quant-math.md) - prerequisite/core units | Arithmetic, algebra, and functions | Probability, expected value, uncertainty, and foundational linear algebra at target-role depth |
| 1B | [Python for quantitative research](04-python-quant.md) - core language units | Basic computer use; start with core language if new | Variables, conditions, loops, functions, collections, debugging, and tests |
| 2 | [Data structures and algorithms](02-dsa-zero-ai.md) | Stage 0 reasoning and basic programming syntax | Complexity, arrays/strings, hashing, sorting/searching, core patterns, correctness, and edge-case testing |
| 3A | [Statistics and advanced mathematics](03-quant-math.md) - later units | Probability and algebra; calculus/linear algebra before relevant advanced units | Estimation, regression, experimental design; advance to optimization/time series only as needed |
| 3B | [Market foundations](06-market-microstructure.md) | Basic probability and arithmetic; no coding prerequisite | Instrument/order basics, spread/costs, risk, and backtest limitations for market-facing roles |
| 4A | [Modern C++ and performance engineering](01-cpp-low-latency.md) | Basic programming and DSA; only needed for C++ systems path | C++ ownership, STL, debugging, tests, and safe memory/lifetime reasoning before concurrency/optimization |
| 4B | [Backend, databases, and networking](05-backend-storage.md) | Programming fundamentals; basic SQL can start earlier | Relational SQL, transactions, data integrity, APIs, and error handling for backend/data roles |
| 5A | [Computer systems and operating systems](07-computer-systems.md) | Basic programming; C++ basics for C++ examples | Processes, memory, OS, networking, concurrency correctness, and measurement for systems roles |
| 5B | Track-specific advanced study | Relevant core stages above | Only the advanced material required by actual target roles and job descriptions |

### Why are some subjects parallel and others optional?

Math and programming can progress in parallel. Statistics follows probability; DSA follows basic coding; computer systems follow programming foundations; and distributed systems follow SQL/backend basics. Market foundations can start once probability basics are comfortable. Systems, backend, and research are distinct specializations: a learner does not need to complete all branches deeply.

## Choose your role-specific path

| Target role | Required core sequence | Advanced topics only when relevant |
|---|---|---|
| **Quantitative researcher** | Probability/statistics → linear algebra → Python/data analysis → research design → markets/instruments | Optimization, econometrics, time series, ML, stochastic processes; advanced degrees may be preferred for some research jobs |
| **Quantitative trader / market maker** | Probability/expected value → mental arithmetic and decision practice → instruments/order mechanics → risk | Options depth, strategy research, and programming depth vary by desk and firm |
| **Quantitative developer** | One programming language → DSA → C++ if target jobs use it → testing/Linux → markets and trading systems | Concurrency, lock-free structures, protocol details, and low-level profiling according to role |
| **Low-latency / performance engineer** | C++ → DSA → OS/computer architecture → networking → measurement | NUMA, kernel bypass, FPGA/HDL, specialized NICs; learn only when target roles need them |
| **Bank quant / strats** | Calculus + linear algebra + probability/statistics → Python/C++ → product mathematics → numerical testing | Stochastic calculus, PDE methods, calibration, and advanced derivatives by desk |
| **Quant ML / research engineer** | Statistics → Python → linear algebra → data engineering → valid model evaluation | Deep learning, distributed training, GPU systems only when evidence and target roles justify |
| **Trading / data infrastructure** | Programming → DSA → SQL/data modeling → networking/backend → Linux/operations | Streaming platforms, specialized protocols, high availability, and low-latency techniques by system |
| **FinTech backend engineer** | Programming → DSA → SQL/transactions → APIs → testing/operations | Distributed systems at scale, event streaming, compliance/product-specific accounting |

## How to use "mandatory" in each syllabus

Each subject page separates:

- **Core:** the minimum that is broadly useful or required for that subject's target track.
- **Must master for this track:** topics that are non-negotiable for roles such as research, trading, quant development, or backend systems.
- **Advanced / role-specific:** optional until a real target job, project, or prerequisite calls for it.
- **Evidence:** something you can derive, implement, test, or explain—not a video watched or page read.

Do not skip the core for your chosen target, but do not attempt to master every optional unit before applying. Compare this curriculum with real job descriptions and update your own requirements matrix.

## Study and progression rules

1. Learn one concept, then solve exercises without looking at the solution.
2. Move on when you can explain the concept, use it on a fresh example, and test common edge cases.
3. Keep a mistake log and revisit difficult items after a delay.
4. Build one small, finished project for your chosen path; use its results to identify the next prerequisite.
5. Revisit job descriptions monthly. Tools and hiring criteria change.

## Resources

- University playlists and course materials are starting points; do assignments, not just videos.
- YouTube search links are searches, not claims that a particular result is official. Prefer the course/instructor channel.
- Suggested books are optional references; library and open course materials are suitable.
- A completed playlist is not mastery. Evidence is independent recall, problem solving, implementation, and explanation.

Return to the [main repository guide](../README.md), [study roadmap](../supporting-materials/ROADMAP.md), [beginner DSA path](../supporting-materials/drills/dsa/FOUNDATIONS.md), or [career guide](../supporting-materials/CAREERS.md).
