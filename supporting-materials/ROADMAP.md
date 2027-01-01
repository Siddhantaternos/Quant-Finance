# Study Roadmap

This is a suggested sequence, not a promise that a fixed number of months leads to a job. Move forward when you can explain and apply the material, not only when a calendar week ends. If you already know a subject, take the diagnostic and skip to the next gap.

## How the curriculum fits together

```mermaid
flowchart TD
    A[Algebra, calculus, Python basics] --> B[Probability, statistics, linear algebra]
    A --> C[Programming fundamentals and Git]
    B --> D[Research methods and numerical methods]
    C --> E[DSA and software testing]
    C --> F[C++ and computer systems]
    E --> G[Databases, networking, backend]
    F --> H[Concurrency and performance]
    D --> I[Markets, instruments, risk]
    G --> I
    H --> I
    I --> J[Choose a role track]
    J --> K[One rigorous project, interview practice, applications]
```

## Stage 0 - Orientation and diagnostic (about 1-2 weeks)

### Do
- Read [the repository introduction](../README.md) and [career guide](CAREERS.md).
- Select one primary target track and, if useful, one adjacent track.
- Review algebra, functions, logarithms, basic programming, and probability.
- Solve a few timed DSA problems; write a small Python script; write a small C++ program if targeting systems.
- Record gaps in [the weekly review template](logs/weekly/_TEMPLATE.md).

### Exit evidence
- A written target role and a short list of real job descriptions.
- A baseline list of strengths and gaps, rather than a guessed study level.
- A working editor, compiler/interpreter, Git, and test workflow.

## Stage 1 - Shared foundations (roughly months 1-3)

Study in parallel, with more hours assigned to weak areas:

1. **Mathematics:** algebra/calculus prerequisites, probability, introductory statistics, and linear algebra. Use [the mathematics syllabus](../syllabus/03-quant-math.md).
2. **Programming:** Python for problem solving and data; C++ fundamentals for systems-oriented roles. Use [Python](../syllabus/04-python-quant.md) and/or [C++](../syllabus/01-cpp-low-latency.md).
3. **DSA:** arrays, strings, hash tables, sorting, searching, trees, graphs, and complexity. Use [the DSA syllabus](../syllabus/02-dsa-zero-ai.md).
4. **Practice habits:** tests, version control, written explanations, and spaced repetition.

### Exit evidence
- Independently solve and explain representative problems across the completed DSA patterns.
- Write small programs with clear interfaces and tests.
- Derive common probability results and explain basic statistical summaries.

## Stage 2 - Core engineering and quantitative methods (roughly months 3-6)

- **Research / ML:** data cleaning, SQL, regression, time series, experimental design, validation, and Python tooling.
- **Quant developer:** modern C++, Linux, memory layout, operating systems, networking, and performance measurement.
- **Backend / infrastructure:** relational modeling, transactions, APIs, reliability, observability, and distributed systems.
- **All tracks:** learn market instruments and basic order-book mechanics; study [systems](../syllabus/07-computer-systems.md), [backend](../syllabus/05-backend-storage.md), and [markets](../syllabus/06-market-microstructure.md) to the depth your target requires.

### Exit evidence
- Reproducible exercises that test a concept rather than just demonstrate syntax.
- A data pipeline, service, or systems benchmark appropriate to the chosen track.
- Ability to explain the costs and limitations of your design or statistical result.

## Stage 3 - Specialization and flagship project (roughly months 6-9)

Choose one primary outcome. Keep the first deliverable narrow and complete.

| Track | First serious deliverable | Specification |
|---|---|---|
| Quant development / low latency | Correct single-threaded limit order book with replay, tests, and measured latency | [Project 1](../projects/01-cpp-limit-order-book/README.md) |
| Quant research / systematic trading | Event-driven backtest with no look-ahead, costs, validation, baselines, and failure analysis | [Project 2](../projects/02-realistic-backtester/README.md) |
| Quant / market-data infrastructure | Harden one existing data or service component with tests, operational notes, and before/after measurements | [Project 3](../projects/03-harden-existing/README.md) |
| Bank quant / strats | Pricing and risk library with independently checked cases, numerical tests, and documented assumptions | Build as a separate, scoped project |
| FinTech backend | Ledger/payment service with atomic transactions, idempotency, reconciliation, tests, and monitoring | Build as a separate, scoped project |

### Exit evidence
- Someone else can install, run, and test the project from the instructions.
- Every headline number has a method, inputs, and limitations.
- You can explain the design, alternatives, and known failure modes without reading the code.

## Stage 4 - Interview readiness and job search (roughly months 9 onward)

- Turn actual job descriptions into a skills matrix; revisit it monthly.
- Practice the relevant interview types: coding, probability, research critique, systems design, market reasoning, or product mathematics.
- Explain projects aloud in two minutes, then answer detailed follow-up questions.
- Apply to eligible internships, graduate programs, and entry roles as they open. Some student recruiting starts months ahead.
- Track applications and feedback in [the outreach log](logs/outreach-pipeline.md).
- If interviews reveal a repeated gap, update the study plan toward that gap.

Employment timelines are uncertain. Study quality, location, eligibility, degree expectations, hiring cycles, and competition all matter; completing this repository cannot guarantee an offer.

## Suggested weekly routine

Adjust the hours to your life. A smaller consistent routine is better than a schedule that harms sleep, work, or coursework.

| Day | Focus | Example output |
|---|---|---|
| Monday | Probability/statistics + programming | One derivation and one small tested implementation |
| Tuesday | DSA + math practice | A timed problem, complexity analysis, and mistake-log entry |
| Wednesday | Linear algebra/calculus + track skill | Written solution or systems/data exercise |
| Thursday | DSA + markets | One blank-file problem and a market concept note |
| Friday | Project work | One small, reviewed feature or experiment |
| Saturday | Timed practice + project | Mock interview or timed set; test and document project |
| Sunday | Review and recovery | Fill weekly template; select next week's three priorities |

### Practice loop

1. Attempt a problem without an editorial or generated solution.
2. Write a brute-force approach and complexity before optimizing.
3. Test edge cases and explain why the implementation is correct.
4. Log the exact mistake in [the DSA log](logs/dsa-mistake-log.md) or [math log](logs/math-error-log.md).
5. Re-solve difficult material after about 3 days and 14 days.

## Repository map

| Folder or file | Purpose |
|---|---|
| [Main README](../README.md) | Introduction and curriculum navigation |
| [CAREERS.md](CAREERS.md) | Role descriptions, skills, and example employers |
| [syllabus/](../syllabus/) | Detailed courses, resources, exercises, and evidence |
| [drills/](drills/) | Blank-file C++, DSA, and Python practice |
| [LeetCode/](../LeetCode/) | Numbered LeetCode notes and solution-code mirror |
| [projects/](../projects/) | Project specifications and implementation areas |
| [logs/](logs/) | Mistake tracking, measurements, outreach, and reviews |
| [assets/](assets/) | Original diagrams for the documentation |
| [`..`](../) | Supplemental guides, drills, logs, assets, and tools |

## Resource policy

Resources are selected as starting points, not as endorsements or required paid products. Course pages and videos can move. Prefer official course pages and university-hosted playlists when possible; report broken links with a pull request. Do the problem sets or implementations, not only the videos.
