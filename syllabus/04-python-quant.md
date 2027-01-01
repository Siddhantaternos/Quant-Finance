# Python for Quantitative Research and Data

Python is widely used for analysis, prototyping, research pipelines, and tooling. Learn the language itself before leaning on scientific libraries, and learn the research method before reaching for machine learning.

## Syllabus

| Unit | Topics to master | Practice evidence |
|---|---|---|
| 1. Core language | Values and types, control flow, functions, collections, comprehensions, exceptions, modules, imports, virtual environments | Small scripts with functions, input validation, and useful error messages |
| 2. Data structures and iteration | Lists, tuples, dictionaries, sets, iterators, generators, unpacking, sorting, `collections` | Parse a stream incrementally; explain memory and time trade-offs |
| 3. Reusable code | Classes where appropriate, dataclasses, type hints, protocols basics, package structure, CLI with `argparse` | A small command-line package with a clear interface |
| 4. Testing and debugging | `pytest`, fixtures, parametrized tests, logging, debugging, exceptions, property-based testing basics | Tests for edge cases and deterministic expected results |
| 5. Data analysis | NumPy arrays, broadcasting, vectorization, pandas or Polars, missing values, joins, grouping, datetime and time zones | Reproducible analysis with explicit schema and data-quality checks |
| 6. Files and formats | CSV, JSON, Parquet, compression, schema evolution, streaming large files | Data reader that validates columns, types, and timestamps |
| 7. Statistics and modeling | SciPy, regression, resampling, feature engineering, baseline models, scikit-learn; PyTorch only when the question warrants it | Compare against a simple baseline using valid splits and metrics |
| 8. Research hygiene | Look-ahead, survivorship and selection bias, leakage, multiple testing, transaction costs, experiment tracking | Walk-forward experiment with costs, benchmark, and failure analysis |
| 9. Performance and production | Profiling, memory use, vectorization, multiprocessing trade-offs, reproducible environments, configuration | Profile before optimization; produce repeatable CLI run and environment instructions |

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

The blank-file practice list is in [`../drills/python/README.md`](../drills/python/README.md). Suggested order:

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
