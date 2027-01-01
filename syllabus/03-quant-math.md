# Quantitative Mathematics

Mathematics is common to quantitative roles, but depth differs. Researchers and bank strats usually need more statistical and mathematical depth; traders need fluent probability and decisions under uncertainty; engineers need enough numerical and statistical literacy to implement, test, and measure correctly.

## What is mandatory?

No single advanced mathematics list is mandatory for every job called "quant." These are the minimum foundations by path:

- **Everyone in a quantitative role:** arithmetic/algebra, functions, quantitative reasoning, probability, expected value, and statistical uncertainty.
- **Quant research / quant ML:** probability, statistics, linear algebra, regression, experimental design, and time-aware validation are core. Optimization/time series depend on the research role.
- **Quant trading:** probability, conditional reasoning, expectation, variance, and decision-making under uncertainty are core. Advanced calculus is not a universal trader prerequisite.
- **Bank quant / strats:** calculus, linear algebra, probability/statistics, numerical methods, and product mathematics are core; depth depends on desk.
- **Quant software / systems:** numerical and statistical literacy, units, distributions, and measurement are important; advanced stochastic calculus is usually not a software prerequisite.

Master the core for the target role. Treat the advanced units below as specialization, not a checklist everyone must finish.

## Prerequisites

Before advanced topics, be comfortable with:
- Fractions, ratios, percentages, exponents, logarithms, and scientific notation.
- Functions, graphs, equations, inequalities, and summation notation.
- Basic trigonometry; complex numbers when a topic requires them.
- Algebraic manipulation without relying on a calculator for every step.

**Practice:** estimate values, rearrange equations, check units, and explain each step. Record recurring errors in [`math-error-log.md`](../supporting-materials/logs/math-error-log.md).

## Course sequence and dependencies

Start with probability and linear algebra alongside calculus as needed. Statistics builds on probability; optimization and numerical methods use calculus/linear algebra; time series uses statistics; stochastic calculus is advanced.

| Unit | Topics to master | Practice and completion evidence | Priority |
|---|---|---|---|
| 1. Probability | Counting; conditional probability; Bayes; independence; random variables; expectation and variance; covariance/correlation; conditional expectation; common distributions; sums and transformations; LLN and CLT. | Solve problems on paper; simulate selected results in Python only after deriving them; distinguish intuition from proof. | **Must master:** all quant paths, depth varies |
| 2. Linear algebra | Vectors and subspaces; matrix operations; rank and null spaces; linear systems; orthogonality and projections; eigenvalues/eigenvectors; positive-definite matrices; least squares; SVD and PCA. | Solve linear systems; derive least squares; implement PCA on a small dataset and explain limitations. | **Must master:** research/ML and strats; core concepts for others |
| 3. Calculus | Limits and continuity; derivatives and chain/product rules; Taylor approximation; integrals; partial derivatives; gradients and Hessians. | Differentiate/integrate by hand; explain Taylor approximation and error; solve small optimization examples. | **Must master:** strats; core concepts for research/ML; role-dependent elsewhere |
| 4. Statistics | Sampling; estimators and bias; standard errors; confidence intervals; hypothesis tests and p-values; likelihood; regression; regularization; bootstrap; multiple testing; Bayesian basics. | Analyze synthetic data; estimate uncertainty; explain assumptions; show how repeated testing creates false discoveries. | **Must master:** research, ML, and risk; basic literacy for everyone |
| 5. Optimization | Convexity; constraints; Lagrange multipliers; gradient methods; regularization; numerical conditioning; basic portfolio optimization. | Implement gradient descent on a known objective; inspect convergence and sensitivity to scaling. | Research/ML, portfolio and strats; advanced |
| 6. Time series and econometrics | Stationarity; autocorrelation; trend/seasonality; AR/MA/ARIMA concepts; volatility clustering; time-aware validation; regime changes; cointegration concepts. | Use chronological splits; compare a simple baseline to a fitted model; explain why random shuffling may leak future information. | Research / systematic trading |
| 7. Numerical methods | Floating-point representation; rounding error; conditioning; root finding; interpolation; numerical integration; Monte Carlo; variance reduction; finite differences. | Compare numerical approximations to known answers; test convergence and numerical stability. | Strats/research; important for numerical quant dev |
| 8. Stochastic processes (advanced) | Brownian motion intuition; martingales; Ito's lemma; stochastic differential equations; risk-neutral pricing concepts. | Derive simple results with guidance; implement a toy path simulation and validate distributional properties. | **Specialization:** derivatives research / advanced strats |

### Mastery gate for the shared math core

Before calling the foundation complete, be able to:
- Solve conditional probability and expectation problems, stating assumptions.
- Explain variance, covariance, sampling uncertainty, and why correlation is not causation.
- Use vectors and matrices to express a small linear system and interpret a least-squares fit.
- Read a regression result critically and identify leakage or repeated-testing risk.
- Derive or explain the calculus/numerical ideas required by your chosen role; do not claim advanced mastery from watching lectures.

## Probability interview toolkit

For each problem, identify the sample space and assumptions before calculating.

- Counting: permutations, combinations, inclusion-exclusion, and symmetry.
- Conditional probability: trees, Bayes' rule, and changing information.
- Expectation: indicator variables, linearity, conditioning, and tail sums.
- Variance/covariance: dependence, correlation limits, and decomposition.
- Sequential decisions: stopping rules, repeated bets, and optional stopping caveats.
- Games and markets: expected value, adverse outcomes, risk of ruin, and position sizing.

Do not memorize a formula without knowing its assumptions. For example, a sample average's standard error depends on sampling assumptions and dependence structure.

## Video lectures and course resources

### Core mathematics

| Study goal | Video course / title | Course material |
|---|---|---|
| Probability | [Harvard STAT 110: Introduction to Probability - full lecture playlist](https://www.youtube.com/playlist?list=PL2SOU6wwxB0uwwH80KTQ6ht66KWxbzTIo) | [Harvard STAT 110 course site](https://stat110.hsites.harvard.edu/) |
| Linear algebra | [MIT 18.06SC Linear Algebra, Fall 2011 - full course playlist](https://www.youtube.com/playlist?list=PL221E2BBF13BECF6C) | [MIT OpenCourseWare 18.06SC](https://ocw.mit.edu/courses/18-06sc-linear-algebra-fall-2011/) |
| Calculus | [MIT OpenCourseWare Single Variable Calculus - lecture videos](https://ocw.mit.edu/courses/18-01sc-single-variable-calculus-fall-2010/) | Use the course notes and problem sets alongside the videos. |
| Statistics intuition | [StatQuest: Statistics Fundamentals - YouTube search](https://www.youtube.com/results?search_query=StatQuest+Statistics+Fundamentals) | Treat videos as intuition; verify with exercises and a statistics text. |
| Optimization | [MIT OpenCourseWare optimization course materials](https://ocw.mit.edu/search/?q=optimization) | Select the level matching your calculus and linear algebra. |

### Finance mathematics (after probability and calculus)

- Start with derivatives, payoffs, discounting, forwards, futures, and options in [`06-market-microstructure.md`](06-market-microstructure.md).
- Use [MIT OpenCourseWare finance courses](https://ocw.mit.edu/search/?q=finance) and a reputable textbook for full derivations.
- Search for a lecture by its specific subject, such as **Black-Scholes Model and the Greeks**, rather than accepting an unexplained formula. Compare assumptions, boundary conditions, and numerical results.

## Applied exercises

1. Derive expected value and variance for a simple discrete random variable, then simulate it.
2. Derive the least-squares solution and compare it to a numerical library result on a small dataset.
3. Construct confidence intervals and explain what repeated sampling means.
4. Fit a simple time-series baseline using a chronological split and compare it with a deliberately shuffled split to see how leakage misleads.
5. Approximate an option price with Monte Carlo; measure error as paths increase and document standard error.
6. Compare portfolio weights under different covariance estimates; explain how estimation error changes the answer.

## Study method

- Solve by hand first; use Python/NumPy as a check, not a substitute for reasoning.
- State assumptions, units, and edge cases.
- Keep a derivation notebook and re-derive key results from a blank page.
- Review errors after roughly 3 and 14 days.
- Log recurring issues in [`math-error-log.md`](../supporting-materials/logs/math-error-log.md).

## Further reading

- *Introduction to Probability* - Blitzstein and Hwang (paired with STAT 110).
- *Introduction to Linear Algebra* - Gilbert Strang (paired with MIT 18.06).
- *All of Statistics* - Larry Wasserman (statistics reference).
- *A Practical Guide to Quantitative Finance Interviews* - Xinfeng Zhou (interview practice; not a substitute for foundations).

These titles are recommendations, not required purchases. Use library or openly available course materials where possible.
