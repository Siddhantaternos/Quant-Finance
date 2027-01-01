# Logical and Technical Thinking for Programmers

This syllabus trains the process behind writing code: turn a vague task into precise steps, reason about state, test claims, debug systematically, and improve a correct solution. It is for beginners and for programmers who can follow examples but struggle to start independently.

> **This is a practice subject, not a talent test.** Progress means you can explain and repeat a reasoning process on a new task. It does not mean you solve every problem quickly.

## What this course is for

By the end, you should be able to:

- Restate a task as inputs, outputs, rules, and constraints.
- Break a task into smaller actions and order them correctly.
- Trace variables and data by hand before running code.
- Identify what information must be remembered as a program runs.
- Turn examples into tests, including edge cases.
- Debug from evidence rather than changing code at random.
- Explain your approach, assumptions, and limitations clearly.
- Improve simple working code without losing correctness.

## Prerequisites

None. If you have not written code before, pair this syllabus with [DSA Foundations](../drills/dsa/FOUNDATIONS.md) and choose one beginner-friendly language. Use small exercises rather than LeetCode at the beginning.

## A repeatable thinking framework

Use this sequence whenever you face an unfamiliar task:

1. **Understand:** What exactly is being requested? What counts as a valid result?
2. **Specify:** Write the inputs, output, constraints, and assumptions.
3. **Example:** Make a tiny normal case and at least one edge case.
4. **Decompose:** Break the solution into actions small enough to explain.
5. **Represent:** Decide what values/state the program needs to remember.
6. **Trace:** Execute the steps by hand and update the state after each action.
7. **Baseline:** Describe the simplest correct approach before optimizing.
8. **Verify:** Check correctness, boundaries, and expected complexity.
9. **Implement:** Translate the tested plan into code.
10. **Reflect:** Find what you learned, what failed, and how to retrieve the idea later.

If you cannot explain the steps in plain language, writing more code usually makes the confusion harder to see.

## Course sequence

| Unit | Concepts to learn | Practice | Move on when you can… |
|---|---|---|---|
| 1. Precise instructions | Inputs, outputs, rules, assumptions, ambiguity, examples | Write instructions for a person to find the largest of a few values; remove every point where they must guess | Describe a small task precisely and identify missing assumptions |
| 2. State and tracing | Variables, changing values, tables, sequence, invariants at an intuitive level | Trace a running total, maximum, and count across a short list | Correctly predict each variable after every step |
| 3. Decisions and repetition | Boolean conditions, branches, loops, loop counters, stopping conditions | Count values matching a rule; trace the condition and update each iteration | Explain why each branch is taken and why the loop terminates |
| 4. Decomposition and functions | Inputs/outputs of a function, one responsibility, helper steps, composition | Turn a word problem into named helper functions before implementing them | Explain what each function receives, guarantees, and returns |
| 5. Collections and indexing | Lists/arrays, strings, indexes, traversal, valid bounds | Find min/max, search for a value, count characters; hand-check first/last positions | State what each index means and test empty/small boundaries |
| 6. Baseline algorithms | Brute force, repeated work, linear vs quadratic growth, simple sorting/searching | Compare scanning a list with checking every pair; count operations on small inputs | Give a simple correct method and estimate how its work grows |
| 7. Data structures as memory | Set, map/hash table, stack, queue, heap, tree, graph as ways to organize information | For each task, state what needs fast access and what operations are frequent | Choose a basic structure because of its operations, not because it is trendy |
| 8. Proof and invariants | Preconditions, postconditions, loop invariant, induction intuition, termination | For a scan that tracks a maximum, state what the current maximum represents after each step | Explain why the method always returns a valid answer and does not miss one |
| 9. Debugging and testing | Expected vs actual behavior, minimal failing input, boundary tests, assertions, logs | Deliberately introduce an off-by-one bug; find the smallest failing case and repair it | Reproduce and localize a bug before editing the implementation |
| 10. Refinement and communication | Complexity, trade-offs, readability, code review, explaining decisions | Explain one solution in two minutes; improve names or structure without changing behavior | Discuss correctness first, then complexity and trade-offs |

## Practice ladder: from ordinary tasks to algorithms

Do these in order. For each task, first solve a tiny example by hand, write steps in plain language, then pseudocode, then code, then tests.

### Level A - Decisions and arithmetic

- Classify a number as negative, zero, or positive.
- Given three numbers, return the largest.
- Convert a number of minutes into hours and remaining minutes.
- Given a price and a fee rate, calculate the fee and final amount; state rounding assumptions.

### Level B - Repetition and accumulation

- Add all values in a list.
- Count how many values satisfy a condition.
- Find minimum and maximum in one pass.
- Calculate a running total and show the total after each item.
- Given daily returns, calculate cumulative value for a tiny sequence, stating the compounding rule.

### Level C - Searching and strings

- Find whether a target appears in a list.
- Return the first index of a target, or a clear not-found result.
- Count letters, digits, or vowels in a string.
- Check whether a string is a palindrome under a clearly stated case/space rule.
- Reverse a list or string, first using a new result and later in place.

### Level D - Compare approaches

- Count how often each value occurs, first with nested loops and later with a map.
- Determine whether two lists contain the same multiset of values.
- Find a pair meeting a simple rule using a brute-force nested loop; then describe which repeated work could be avoided.
- Sort a few values by hand using two different elementary strategies and count comparisons.

### Level E - Small algorithmic patterns

Only after Levels A-D feel manageable:

- Use two pointers to inspect a sorted list from both ends.
- Use a sliding window to maintain a property of a contiguous range.
- Use a stack to match opening and closing symbols.
- Use a queue for level-by-level exploration of a small graph.
- Define a tiny dynamic-programming state in words before writing a recurrence.

These are exercises, not a requirement to rush into interview problems. If a level is difficult, repeat it with smaller inputs or a different programming language.

## Core technical habits

### Make examples do work

Write a trace table before implementation:

| Step | Current input/item | State before | Decision | State after |
|---:|---|---|---|---|
| 1 | | | | |

Choose examples that distinguish possible interpretations. Include a smallest input, duplicates, boundary values, and no-answer cases where relevant.

### Name the state

Every variable should have a reason to exist. Be able to complete:

- "`current_max` means the largest value seen so far."
- "`left` and `right` delimit the part of the input not yet ruled out."
- "`counts[x]` means the number of times value `x` has appeared so far."
- "`dp[s]` means ______."

If the meaning changes during the algorithm, split it into separate variables or rewrite the approach.

### Debug in a fixed order

1. Reproduce the failure reliably.
2. Reduce the input until it is a minimal failing example.
3. Write the expected result and the actual result.
4. Trace variables until the first point they diverge.
5. Identify the incorrect assumption or state update.
6. Fix the cause, not just the visible symptom.
7. Add the failing case as a regression test.

### Optimize only after correctness

- State the simple solution and its complexity.
- Identify the expensive repeated operation.
- Choose an optimization that removes that work.
- Explain why the optimized version is still correct.
- Compare using representative inputs; do not assume faster from fewer lines.

## Weekly practice plan

Use 30-60 minutes per session, 4-5 days per week if practical. Adjust to your circumstances.

| Session | Activity | Record |
|---|---|---|
| 1 | Watch or read one short concept; close it and write the idea from memory | What I can explain without notes |
| 2 | Solve two tiny paper exercises and trace every state change | First incorrect assumption |
| 3 | Implement one exercise in your chosen language and test boundaries | Test cases and result |
| 4 | Re-solve a previous exercise without looking; then change one requirement | What transferred and what did not |
| 5 | Review a bug or compare two approaches; explain the trade-off aloud | Next practice target |

Keep a small notebook or use the [DSA progress tracker](../drills/dsa/PROGRESS.md). Consistency and retrieval matter more than long sessions.

## Videos and resources

Watch actively and pause to predict the next step. These are direct links to introductory lectures:

1. [CS50x 2024 - Lecture 0 - Scratch](https://youtu.be/3LPJfIKxwWc) - computational thinking, inputs/outputs, algorithms, pseudocode, functions, conditions, and loops.
2. [CS50x 2024 - Lecture 1 - C](https://youtu.be/cwtpLIWylAw) - variables, expressions, conditionals, loops, and translating a plan into code.
3. [CS50x 2024 - Lecture 2 - Arrays](https://youtu.be/4vU4aEFmTSo) - arrays, strings, memory, and processing collections.
4. [CS50x 2024 - Lecture 3 - Algorithms](https://youtu.be/jZzyERW7h1A) - searching, sorting, recursion, and running time.
5. [Visualization and Comparison of Sorting Algorithms](https://youtu.be/ZZuD6iUe3Pc) - visual intuition; pause and predict comparisons and swaps.

Course exercises:
- [CS50x Week 0: Scratch and computational thinking](https://cs50.harvard.edu/x/2024/weeks/0/)
- [CS50x Week 1: C fundamentals](https://cs50.harvard.edu/x/2024/weeks/1/)
- [CS50x Week 2: Arrays](https://cs50.harvard.edu/x/2024/weeks/2/)
- [CS50x Week 3: Algorithms](https://cs50.harvard.edu/x/2024/weeks/3/)

Videos are not mastery. Attempt the examples and exercises yourself, and follow course/platform terms.

## Mastery checks

You are ready to move from this syllabus into regular DSA practice when you can:

- Turn a new small task into precise inputs, output, and assumptions.
- Trace a loop over a list without losing track of its variables.
- Write functions, conditions, loops, and basic list/string operations in one language.
- Produce a brute-force approach before reaching for a pattern.
- Test smallest, typical, and boundary cases.
- Explain what your state means and why the result is correct.
- Debug one failure by finding a minimal counterexample.

Then continue to the [DSA syllabus](02-dsa-zero-ai.md), the [from-scratch DSA workbook](../drills/dsa/WORKBOOK.md), and only then beginner LeetCode questions as appropriate.

## Related courses

- [Beginner DSA foundations and gentle LeetCode on-ramp](../drills/dsa/FOUNDATIONS.md)
- [Data structures and algorithm patterns](02-dsa-zero-ai.md)
- [Python for quantitative research](04-python-quant.md)
- [C++ programming and performance engineering](01-cpp-low-latency.md)
- [Syllabus order and prerequisite map](README.md)
