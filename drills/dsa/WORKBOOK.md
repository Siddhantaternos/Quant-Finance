# DSA Problem-Solving Workbook

Use this page for every new problem. The aim is to build a repeatable thinking process: understand the task, discover structure, justify an algorithm, implement it carefully, and learn from what went wrong.

> **New to coding or LeetCode feels too hard?** Start with [`FOUNDATIONS.md`](FOUNDATIONS.md) first. It teaches the reasoning and basic programming needed before interview-style problems.

## Watch before problem practice

These are direct links to specific videos, ordered from computational thinking to basic algorithms. Watch actively: pause, predict, trace, and attempt the exercise before continuing.

1. [CS50x 2024 - Lecture 0 - Scratch](https://youtu.be/3LPJfIKxwWc) — Inputs/outputs, decomposition, algorithms, pseudocode, conditions, and loops.
2. [CS50x 2024 - Lecture 1 - C](https://youtu.be/cwtpLIWylAw) — Variables, conditionals, loops, and translating ideas into code.
3. [CS50x 2024 - Lecture 2 - Arrays](https://youtu.be/4vU4aEFmTSo) — Arrays, strings, and reasoning over collections.
4. [CS50x 2024 - Lecture 3 - Algorithms](https://youtu.be/jZzyERW7h1A) — Searching, sorting, recursion, and algorithmic running time.
5. [Visualization and Comparison of Sorting Algorithms](https://youtu.be/ZZuD6iUe3Pc) — Visual intuition for sorting; predict each comparison and swap.

For the beginner route, exercises, and readiness checks before LeetCode, see [`FOUNDATIONS.md`](FOUNDATIONS.md).

## The reasoning loop

```mermaid
flowchart TD
    A[Understand the task] --> B[Model inputs and constraints]
    B --> C[Work tiny examples by hand]
    C --> D[Find a simple baseline]
    D --> E[Identify bottleneck and useful invariant]
    E --> F[Propose a better approach]
    F --> G[Prove correctness and analyze complexity]
    G --> H[Implement from a blank file]
    H --> I[Dry run and test edge cases]
    I --> J{Correct and explainable?}
    J -- No --> K[Debug the smallest counterexample]
    K --> E
    J -- Yes --> L[Record and schedule re-solves]
```

## Step 1: Understand exactly what is being asked

Before choosing a pattern:

- What is the input? What is the required output?
- Is the output a value, index, pair, count, path, set, or in-place mutation?
- Are duplicates allowed? Is the input sorted? Can values be negative?
- Can there be no answer? Is there guaranteed to be exactly one?
- What do the constraints say about input size, value range, memory, or recursion?
- What does "valid" mean in this problem? Write it precisely.

Rewrite the prompt in your own words. Do not copy the full prompt into your notes.

## Step 2: Build a small mental model

Create one normal example and one edge case yourself. For each, write the state after every important operation.

Useful questions:

- What information would I need to remember while scanning?
- Which earlier choices affect the current decision?
- Does order matter? Can I reorder or sort without changing the answer?
- Is there a monotone condition I can binary-search?
- Is there a repeated subproblem?
- Does the input describe relationships or connectivity?
- Can I describe a prefix, window, invariant, state, or recurrence?

If you cannot explain the task on a tiny example, do not code yet.

## Step 3: Write a baseline before optimizing

Find the simplest correct approach, even if it is too slow.

1. Describe it in one or two sentences.
2. Write pseudocode or trace it by hand.
3. Count the repeated work.
4. Estimate time and extra space using the input constraints.
5. Test it mentally on a small counterexample.

The baseline helps identify the actual bottleneck. Do not guess an advanced pattern because it sounds familiar.

## Step 4: Discover the useful structure

Ask what operation is expensive in the baseline and what data structure or invariant could make it cheaper:

| Bottleneck or clue | Questions to ask |
|---|---|
| Repeated search | Can a hash table, sorted order, or index remove the search? |
| Contiguous range | Can prefix sums or a sliding window maintain the needed information? |
| Ordered next/previous item | Could a stack or monotonic structure capture unresolved elements? |
| Repeated best/minimum choice | Would a heap maintain the current candidate efficiently? |
| Relationships | Is this a graph, tree, connectivity, or dependency problem? |
| Choices over time | Can I define a DP state that contains exactly the information needed for the future? |
| Monotone yes/no property | Can I binary-search the answer and prove the predicate is monotone? |
| Need to enumerate valid arrangements | Is backtracking appropriate, and can invalid branches be pruned safely? |

These are clues, not recipes. State why the chosen structure fits this problem.

## Step 5: State the invariant or state

Before coding, finish one of these sentences:

- **Loop invariant:** "Before iteration `i`, the data structure contains ___ and therefore ___."
- **Two pointers:** "Everything outside the interval ___ has already been ruled out because ___."
- **Sliding window:** "The current window always satisfies ___; after moving a boundary, I restore it by ___."
- **Binary search:** "The answer space is ordered by ___, and predicate ___ changes from ___ to ___ only once."
- **Graph traversal:** "When a node is visited, ___ is guaranteed; each edge/node is processed at most ___."
- **Dynamic programming:** "`dp[state]` means ___; transition ___ follows because ___; base cases are ___."
- **Greedy:** "Choosing ___ is safe because it can be exchanged with any optimal solution without making it worse."

If you cannot state the invariant, state, or greedy argument, pause and work through more examples.

## Step 6: Prove correctness and complexity

### Correctness check

Explain:
1. Why the algorithm handles every valid input.
2. Why it never accepts an invalid answer.
3. Why it cannot miss a valid answer.
4. Why it terminates.

For iterative algorithms, use initialization → maintenance → termination. For recursion/DP, explain why the recurrence covers the choices and why base cases are correct. For greedy methods, provide an exchange argument or a counterexample to the tempting alternative.

### Complexity check

- Name the input sizes (for example `n` items and `m` edges).
- Count the dominant loops/recursive calls.
- Include sorting and data-structure operations.
- Distinguish auxiliary space from output space.
- State assumptions, such as average-case hash-table operations.

## Step 7: Implement from a blank file

- Use clear names that express what values represent.
- Match the required function signature exactly.
- Keep each variable's meaning stable.
- Make index and boundary conditions explicit.
- Prefer a simple correct implementation over clever compression.
- Compile/run and test before submitting.

If stuck, take a hint in stages: (1) category, (2) key observation, (3) algorithm outline, (4) editorial. Record the highest hint level used. Close the hint, explain the approach from memory, and reimplement it later. A hinted solve is practice, but not an independent solve.

## Step 8: Test deliberately

Try relevant cases rather than only the provided example:

- Empty input, if allowed; smallest legal input.
- One element; two elements.
- Duplicates; all values equal.
- Negative, zero, and positive values if allowed.
- Already sorted and reverse sorted.
- Answer at the beginning/end; no answer; multiple valid answers.
- Maximum constraint and values near numeric bounds.
- Cycles, disconnected components, repeated edges, or self-loops for graph problems when applicable.
- Recursion depth and state count for recursive/DP problems.

For each failing test, find the smallest counterexample that still fails.

## Step 9: Review and retrieve

After a successful solve, close the code and explain the core idea aloud in under two minutes. Then schedule:

- **D+1:** explain the invariant/state without looking.
- **D+3:** implement again from a blank file.
- **D+14:** solve again or apply the idea to a different problem.
- **Later mixed review:** choose a problem without seeing its pattern label.

Mark a problem **independent** only if you solved and explained it without hints. Mark it **recovered** if you learned from a hint/editorial and then successfully re-solved it after a delay.

## Short reflection after each problem

Answer these in your note:

1. What clue did I miss or notice?
2. What was my first incorrect assumption?
3. What invariant/state made the solution work?
4. What is the smallest test that would have caught my bug?
5. What superficially similar problem would use a different approach?

Use [`templates/problem-notes.md`](templates/problem-notes.md) for a copyable record. Keep the overall review in [`PROGRESS.md`](PROGRESS.md) and recurring mistakes in [`../../logs/dsa-mistake-log.md`](../../logs/dsa-mistake-log.md).
