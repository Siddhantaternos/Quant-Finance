<p align="center">
  <img src="supporting-materials/assets/quant-finance-roadmap.svg" alt="Quant Finance Learning Roadmap" width="100%" />
</p>

<p align="center">
  <a href="syllabus/03-quant-math.md"><img src="https://img.shields.io/badge/Mathematics-Probability_%26_Stats-276678?style=for-the-badge&logo=matplotlib&logoColor=white" alt="Mathematics"/></a>
  <a href="syllabus/01-cpp-low-latency.md"><img src="https://img.shields.io/badge/C%2B%2B-Modern_%26_Low--Latency-2B6CB0?style=for-the-badge&logo=cplusplus&logoColor=white" alt="C++"/></a>
  <a href="syllabus/04-python-quant.md"><img src="https://img.shields.io/badge/Python-Data_%26_Quant-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python"/></a>
  <a href="syllabus/05-backend-storage.md"><img src="https://img.shields.io/badge/Backend-SQL_%26_Distributed-2E86AB?style=for-the-badge&logo=postgresql&logoColor=white" alt="Backend"/></a>
  <a href="syllabus/02-dsa-zero-ai.md"><img src="https://img.shields.io/badge/DSA-Zero--AI_Blank--File-4CAF50?style=for-the-badge&logo=leetcode&logoColor=white" alt="DSA"/></a>
  <a href="syllabus/06-market-microstructure.md"><img src="https://img.shields.io/badge/Markets-Trading_%26_Microstructure-FF6B35?style=for-the-badge&logo=tradingview&logoColor=white" alt="Markets"/></a>
  <a href="syllabus/07-computer-systems.md"><img src="https://img.shields.io/badge/Systems-Linux_%26_Hardware-6B7280?style=for-the-badge&logo=linux&logoColor=white" alt="Systems"/></a>
</p>

<p align="center">
  <a href="supporting-materials/LICENSE-MIT"><img src="https://img.shields.io/badge/License-MIT-yellow.svg?style=flat-square" alt="License: MIT"/></a>
  <a href="supporting-materials/CAREERS.md"><img src="https://img.shields.io/badge/Careers-Roles_%26_Skills-153B50?style=flat-square" alt="Careers"/></a>
</p>

---

<h1 align="center">Quant Finance: From Foundations to Career</h1>

<p align="center">
  <b>A university-style, self-study curriculum for aspiring quantitative finance professionals.</b><br>
  Organised as a detailed syllabus covering mathematics, programming, systems, data structures, markets, and trading — with video resources, practice targets, and project specifications.
</p>

---

## Introduction

Quantitative finance sits at the intersection of mathematics, computer science, and financial markets. It is the discipline of using rigorous quantitative methods to understand markets, price instruments, manage risk, and execute trading strategies. Whether your goal is to become a **quant researcher**, **quant trader**, **quant developer**, or **financial engineer**, the foundations are the same: strong mathematics, disciplined programming, and deep market literacy.

This repository is a **structured roadmap**, not a random collection of links. It is organised like a university curriculum:

1. **Read this README** for the introduction and overall roadmap.
2. **Choose your track** based on your target role using [role descriptions and skill profiles](supporting-materials/CAREERS.md#1-role-guide).
3. **Follow the [syllabus directory](syllabus/README.md)** for the recommended subject order and track-specific subsets. Each course page includes topics, resources, practice, and completion evidence.
4. **New to coding or LeetCode?** Start with [DSA Foundations](supporting-materials/drills/dsa/FOUNDATIONS.md); then use the [reasoning workbook](supporting-materials/drills/dsa/WORKBOOK.md), [personal solution folders](supporting-materials/drills/dsa/leetcode/README.md), and [spaced-repetition tracker](supporting-materials/drills/dsa/PROGRESS.md). Your notes and code are also available in the local [`LeetCode/` mirror](LeetCode/README.md), alongside the original [LeetCode solutions repository](https://github.com/Siddhantaternos/LeetCode).
5. **Build projects** from the `projects/` folder to turn study into evidence.
6. **Track your progress** using the templates in [`logs`](supporting-materials/logs/).

> **Important disclaimer:** Quant finance is not one job, and no single learner needs every topic in this repository. Mathematics, programming, and careful reasoning are common foundations; deeper specialisation depends on the role. This guide is educational, not a promise of employment or financial advice. Hiring requirements vary by firm, location, and year.

---

## Curriculum Roadmap

```mermaid
flowchart LR
    A[Prerequisites<br/>Logic + Algebra + Basic Coding] --> B[Shared Foundations<br/>Probability + Programming]
    B --> C[Core Skills<br/>Statistics + DSA]
    C --> D[Market and Data Basics]
    D --> E[Choose a Track<br/>Research / Trading / Systems / Backend]
    E --> F[Build & Test<br/>Focused Project]
    F --> G[Apply & Improve<br/>Evidence-Led Practice]
```

### Study Sequence

| Phase | Focus | Syllabi | Primary Outcome |
|:------|:------|:--------|:----------------|
| **Stage 0** | Logic and prerequisites | [DSA Foundations](supporting-materials/drills/dsa/FOUNDATIONS.md) → algebra and basic coding | Can trace examples and write simple steps, loops, and functions |
| **Stage 1** | Shared foundation (in parallel) | Probability/linear algebra → Python basics → core DSA | Can reason about uncertainty and write/debug small programs |
| **Stage 2** | Common domain basics | Market instruments, data quality, testing, Git | Understands the data and financial context relevant to the target |
| **Stage 3** | Choose a specialization | Research / trading / C++ systems / backend | Masters the required tools for one role family; other branches are optional |
| **Stage 4** | Evidence and applications | One focused project → interview practice → applications | Can demonstrate, test, and explain relevant work |

The sequence shows prerequisites, not a requirement to master every subject here. Use the [syllabus map](syllabus/README.md) to see what is shared, role-specific, and advanced.

## Start here

1. Read the [career guide](supporting-materials/CAREERS.md) to understand role families and decide which work interests you.
2. Follow the [12-month roadmap](supporting-materials/ROADMAP.md) for a suggested sequence, milestones, and weekly review.
3. Use the detailed syllabi below. Do not try to study every advanced section at once; start with the shared core, then specialize.
4. Build one project from the [project specifications](#projects-that-turn-study-into-evidence), document how you tested it, and track mistakes in the logs.

### Curriculum at a glance

| Order | Study area | Detailed syllabus | Applies most deeply to |
|---:|---|---|---|
| 0 | Logical and technical thinking | [Dedicated reasoning syllabus](syllabus/00-logical-and-technical-thinking.md) | Everyone building coding/problem-solving ability |
| 0A | Beginner logic and coding prerequisites | [Beginner DSA foundations](supporting-materials/drills/dsa/FOUNDATIONS.md) | Anyone new to coding |
| 1 | Mathematics | [Quantitative mathematics](syllabus/03-quant-math.md) | All quant roles; depth depends on track |
| 2 | Python fundamentals and data | [Python for quantitative research](syllabus/04-python-quant.md) | Research/ML; useful for analysis across roles |
| 3 | Algorithms | [Data structures and algorithms](syllabus/02-dsa-zero-ai.md) | Software/quant developer interviews; core concepts broadly useful |
| 4 | Markets and trading | [Instruments, market structure, and risk](syllabus/06-market-microstructure.md) | Trading, research, strats, and market-facing engineering |
| 5 | Modern C++ | [C++ and performance engineering](syllabus/01-cpp-low-latency.md) | Quant development and performance systems |
| 6 | Databases and backend | [Storage, SQL, networking, and services](syllabus/05-backend-storage.md) | Backend, infrastructure, and research data workflows |
| 7 | Machines and operating systems | [Computer systems and hardware](syllabus/07-computer-systems.md) | Systems and low-latency engineering |

For the recommended sequence and track-specific study subsets, open the [syllabus directory](syllabus/README.md).

For a step-by-step problem-solving method and a GitHub-tracked workspace for your own LeetCode implementations, use the [DSA Practice Lab](supporting-materials/drills/dsa/README.md).

### My LeetCode progress

[![LeetCode solutions progress](supporting-materials/assets/leetcode-progress.svg)](https://github.com/Siddhantaternos/LeetCode)

The green bar counts unique numbered Markdown problem files in my [LeetCode solutions repository](https://github.com/Siddhantaternos/LeetCode) toward a goal of **100**. It is a repository-based practice tracker, not LeetCode's official accepted-submission statistic. It does not refresh automatically. Run `python supporting-materials/scripts/update_leetcode_progress.py` from the repository root, then commit the updated `supporting-materials/assets/leetcode-progress.svg`. A Windows-compatible local mirror of my notes and solution code is in [`LeetCode/`](LeetCode/README.md); full problem prompts remain linked to the source repo and LeetCode.

### Pick a starting track

| If you are aiming for… | Begin with | Then emphasize |
|---|---|---|
| Quant research / ML | Mathematics → Python → research methods | Statistics, data quality, time series, validation, and clear research writing |
| Quant trading | Probability → market mechanics → decision practice | Expected value, mental arithmetic, instruments, execution, and risk |
| Quant development | C++ → DSA → computer systems | Linux, memory, concurrency, networking, testing, and measured performance |
| Bank quant / strats | Mathematics → Python/C++ → derivatives | Numerical methods, pricing, hedging, model testing, and documentation |
| Trading or FinTech backend | DSA → one production language → SQL | Transactions, APIs, distributed systems, reliability, and operations |

These are starting points, not rigid boundaries. See the [career guide](supporting-materials/CAREERS.md) for role descriptions and example employers.

## How to study this guide

For each topic:

1. **Learn:** use the listed lecture or reading and take concise notes.
2. **Recall:** close the material and explain the idea from memory.
3. **Practice:** solve problems or implement a small example without copying a solution.
4. **Verify:** test edge cases, derive expected results, or compare against a trusted reference.
5. **Reflect:** write down what failed and schedule a re-solve.

Videos are a starting point, not proof of mastery. Pause often, solve the exercises, and keep a record of what you can explain and implement independently. AI tools may help explain or review work after your attempt; follow course, interview, and employer rules.

## Projects that turn study into evidence

| Project | Best fit | What a strong submission demonstrates |
|---|---|---|
| [C++ limit order book](projects/01-cpp-limit-order-book/README.md) | Quant developer / systems | Correct order handling, deterministic tests, measured performance, and documented limitations |
| [Realistic backtester](projects/02-realistic-backtester/README.md) | Quant research / trading | Chronological evaluation, explicit costs, no look-ahead, baselines, and failure analysis |
| [Harden an existing system](projects/03-harden-existing/README.md) | Engineering / infrastructure | Reproducible runs, tests, profiling, architecture notes, and before/after evidence |

Finish one small, rigorous project before adding features or starting several more. A clean explanation and honest methodology are more valuable than unsupported performance claims.

## Repository map

```text
README.md          Introduction, roadmap, and LeetCode progress bar
projects/          Quant-finance project specifications
syllabus/          Ordered curriculum and subject syllabi
LeetCode/          Local mirror of LeetCode notes and solution code
supporting-materials/
  CAREERS.md       Role profiles and example employers
  ROADMAP.md       Study sequence and weekly routine
  drills/          DSA foundations, workbook, and practice templates
  logs/            Mistake logs, measurements, and reviews
  assets/          Roadmap artwork and progress bar
  scripts/         Manual LeetCode progress-bar generator
  .github/         Archived workflow and pull-request template
  LICENSE*         License texts
```

See the [supporting-materials index](supporting-materials/README.md) for the contents of the catch-all folder and the [study roadmap](supporting-materials/ROADMAP.md#repository-map) for how the curriculum fits together.

## Use, improve, and keep current

- Adapt the pace to your background, education, location, and available time.
- Check the linked course pages and official employer career pages; videos, requirements, and openings can change.
- Suggestions and corrections are welcome through issues or pull requests. Please include a source for factual changes.
- This guide is not affiliated with any university or employer. Course names and company names belong to their respective owners.

The learning-plan materials retain their [MIT license](supporting-materials/LICENSE-MIT). The pre-existing repository material remains under the [Apache License 2.0](supporting-materials/LICENSE).
