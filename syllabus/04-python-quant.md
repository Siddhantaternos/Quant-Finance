# Python for Quantitative Research and Data

Python is widely used for analysis, prototyping, research pipelines, and tooling. Learn the language itself before leaning on scientific libraries, and learn the research method before reaching for machine learning.

## What is mandatory?

- **Any role that expects Python:** master the core language, functions, collections, debugging, and tests before libraries.
- **Quant research / quant ML:** Python, NumPy or equivalent arrays, tabular data, plotting, SQL basics, reproducibility, and leakage-aware validation are core job skills.
- **Quant trading:** Python is useful for analysis and simulations; whether it is an interview requirement depends on the desk.
- **C++ quant development / low latency:** Python is useful for scripts and analysis, but it does not replace the required C++ and systems skills.
- **Backend engineering:** learn the production language named by the role; this syllabus is not a replacement for backend-specific training.

Do not treat PyTorch, distributed training, or every data library as mandatory. Add them only when the research problem or target role needs them.

## Prerequisites and order

Basic computer use is enough to start. Learn the core language and testing first; then collections/iteration; then tabular data and SQL; then research and modeling. Use the [beginner DSA path](../supporting-materials/drills/dsa/FOUNDATIONS.md) if conditions, loops, functions, and lists are new.

## Syllabus

| Unit | Topics to master | Practice evidence |
|---|---|---|
| 1. Core language | Values and types, control flow, functions, collections, exceptions, modules, imports, virtual environments | Small scripts with functions, input validation, and useful errors |
| 2. Core data structures and iteration | Lists, tuples, dictionaries, sets, iterators, generators, sorting, `collections` | Parse a stream incrementally; explain memory and time trade-offs |
| 3. Testing and debugging | `pytest`, fixtures, parametrized tests, logging, debugging, exceptions | Tests for edge cases and deterministic expected results |
| 4. Reusable code | Type hints, dataclasses, package structure, CLI with `argparse`; classes when appropriate | A small command-line package with a clear interface |
| 5. Files and formats | CSV, JSON, Parquet, compression, schema, streaming large files | Data reader that validates columns, types, and timestamps |
| 6. Data analysis | NumPy arrays, broadcasting, vectorization, pandas or Polars, missing values, joins, grouping, datetime and time zones | Reproducible analysis with explicit schema and data-quality checks |
| 7. Statistics and modeling | SciPy, regression, resampling, feature engineering, baselines, scikit-learn; PyTorch when justified | Compare with a simple baseline using valid splits and metrics |
| 8. Research hygiene | Look-ahead, survivorship and selection bias, leakage, multiple testing, transaction costs, experiment tracking | Walk-forward experiment with costs, benchmark, and failure analysis |
| 9. Performance and production | Profiling, memory use, vectorization, multiprocessing trade-offs, reproducible environments | Profile before optimizing; produce a repeatable run |

### Core completion gate

For quant research work, do not move to modeling until you can load and validate data, write tested transformations, explain missing-data choices, calculate a baseline, and split time-series data without future leakage.

## Quant workflow skills

- Load data with explicit assumptions about timezone, calendar, corporate actions, and missing observations.
- Keep raw inputs separate from transformed data; record provenance and versions.
- Use vectorized operations when appropriate, but prioritize clear, verified calculations.
- Split financial time series chronologically; fit transformations only on training data.
- Avoid accidentally using future prices, revised data, or future-derived labels.
- Include spreads, commissions, fees, slippage, and realistic execution assumptions when evaluating a strategy.
- Compare against simple baselines; report drawdowns and uncertainty, not just a headline Sharpe ratio.
- Keep exploratory work separate from tested reusable code.

## Starter exercises

The blank-file practice list is in [`README.md`](../supporting-materials/drills/python/README.md). Suggested order:

1. Parse a CSV and validate its schema.
2. Calculate rolling statistics with a clear warm-up policy.
3. Build a command-line tool that summarizes a dataset.
4. Read a large tick file incrementally using a generator.
5. Add tests for a fee/slippage calculator.
6. Implement a simple event-driven backtest with strict chronological processing.
7. Compare a baseline signal to a candidate using a walk-forward split.

## Video and reference resources

- [MIT 6.0001 Introduction to Computer Science and Programming in Python, Fall 2016 - playlist](https://www.youtube.com/playlist?list=PLUl4u3cNGP63WbdFxL8giv4yhgdMGaZNA)
- [MIT 6.0001 course materials](https://ocw.mit.edu/courses/6-0001-introduction-to-computer-science-and-programming-in-python-fall-2016/)
- [Python official tutorial](https://docs.python.org/3/tutorial/)
- [NumPy quickstart](https://numpy.org/doc/stable/user/quickstart.html)
- [pandas getting started](https://pandas.pydata.org/docs/getting_started/index.html)
- [pytest getting started](https://docs.pytest.org/en/stable/getting-started.html)

## Completion evidence

- Can write a tested CLI or small package without a notebook-only workflow.
- Can explain data types, missing-data choices, vectorization, and chronological validation.
- Can reproduce an analysis from documented inputs and commands.
- Can identify at least one plausible source of bias in a backtest and test for it.
