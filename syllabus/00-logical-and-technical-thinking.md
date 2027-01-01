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

None. If you have not written code before, pair this syllabus with [DSA Foundations](../supporting-materials/drills/dsa/FOUNDATIONS.md) and choose one beginner-friendly language. Use small exercises rather than LeetCode at the beginning.

## Course index

Follow the levels **in order**. Each level has a specific video, practice assignment, and readiness gate. Rewatching is fine; move on when you can do the gate without copying.

| Sequence | Level | Main goal | Video |
|---:|---|---|---|
| 0 | [Basic: Think in steps](#basic-think-in-steps) | Understand a task, inputs/outputs, algorithms, and pseudocode before coding | [CS50x 2024 - Lecture 0 - Scratch](https://youtu.be/3LPJfIKxwWc) |
| 1 | [Level 1: Code the steps](#level-1-code-the-steps) | Use variables, conditions, loops, and functions | [CS50x 2024 - Lecture 1 - C](https://youtu.be/cwtpLIWylAw) |
| 2 | [Level 2: Reason about collections](#level-2-reason-about-collections) | Trace arrays, strings, indexes, and simple searches | [CS50x 2024 - Lecture 2 - Arrays](https://youtu.be/4vU4aEFmTSo) |
| 3 | [Level 3: Think in algorithms](#level-3-think-in-algorithms) | Compare approaches, reason about correctness and running time | [CS50x 2024 - Lecture 3 - Algorithms](https://youtu.be/jZzyERW7h1A) |

### How to use every video

1. Watch only the section related to the current level; pause often.
2. Before the instructor reveals a step, predict what should happen next.
3. After the video, close it and write the idea in your own words.
4. Do that level's exercises without copying code or notes.
5. Use the readiness gate. If it is not comfortable yet, repeat the level with smaller examples.
6. Tick the level as complete only after you can demonstrate the skill from a blank page.

You can learn the concepts in C, C++, or Python. The CS50 lectures use C; focus first on the language-independent logic, then implement the exercises in **one** language of your choice.

## Basic: Think in steps

**Watch:** [CS50x 2024 - Lecture 0 - Scratch](https://youtu.be/3LPJfIKxwWc)<br>
**Course notes:** [CS50x Week 0 - Scratch and computational thinking](https://cs50.harvard.edu/x/2024/weeks/0/)

**Learn**
- What a problem's inputs and outputs are.
- How to turn a goal into a finite sequence of clear instructions.
- How to break a large task into smaller tasks.
- What an algorithm and pseudocode are.
- How to trace a sequence by hand.

**Do without coding**
- Write instructions to find the largest of three numbers. Make each instruction precise enough that another person can follow it literally.
- Trace a running total for `[4, 1, 7]`; show the total after each value.
- For a list of temperatures, write down the input, requested output, assumptions, and one edge case.

**Ready for Level 1 when**
- [ ] You can explain the input and output of a small task.
- [ ] You can write ordered steps without leaving decisions implicit.
- [ ] You can trace changing values on paper and predict the result.

## Level 1: Code the steps

**Watch:** [CS50x 2024 - Lecture 1 - C](https://youtu.be/cwtpLIWylAw)<br>
**Course notes:** [CS50x Week 1 - C](https://cs50.harvard.edu/x/2024/weeks/1/)

**Learn**
- Values, variables, expressions, and assignment.
- Comparisons and Boolean conditions.
- `if / else` decisions.
- `for` and `while` loops, updates, and stopping conditions.
- Functions: inputs, return values, and one clear responsibility.

**Build**
- A function that classifies a number as negative, zero, or positive.
- A loop that counts how many numbers meet a condition.
- A function that converts minutes to hours and remaining minutes.
- A multiplication table for a chosen number.

Trace every loop with a small table: counter, current value, decision, and state after the step.

**Ready for Level 2 when**
- [ ] You can write and call a function with inputs and a return value.
- [ ] You can explain what changes during each loop iteration.
- [ ] You can state why the loop stops.
- [ ] You can test at least one boundary case.

## Level 2: Reason about collections

**Watch:** [CS50x 2024 - Lecture 2 - Arrays](https://youtu.be/4vU4aEFmTSo)<br>
**Course notes:** [CS50x Week 2 - Arrays](https://cs50.harvard.edu/x/2024/weeks/2/)

**Learn**
- Arrays/lists and strings as ordered collections.
- Indexes, valid bounds, and off-by-one errors.
- Visiting each item with a loop.
- Maintaining state such as a count, sum, current maximum, or found/not-found flag.
- Simple linear search.

**Build**
- Find the sum, minimum, and maximum of a list.
- Count how many times a target appears.
- Return the first index of a target, or report that it is absent.
- Count vowels in a word.
- Check a palindrome using a clearly stated rule about spaces and letter case.

For each, test the smallest input, repeated values, and a case where the target is missing.

**Ready for Level 3 when**
- [ ] You can explain what each index refers to.
- [ ] You can trace a scan over a list without losing track of state.
- [ ] You can handle the first and last positions correctly.
- [ ] You can describe and test the not-found case.

## Level 3: Think in algorithms

**Watch in order**
1. [CS50x 2024 - Lecture 3 - Algorithms](https://youtu.be/jZzyERW7h1A)<br>
   [Course notes: CS50x Week 3 - Algorithms](https://cs50.harvard.edu/x/2024/weeks/3/)
2. [Visualization and Comparison of Sorting Algorithms](https://youtu.be/ZZuD6iUe3Pc)<br>
   Pause and predict each comparison or swap.

**Learn**
- Brute force: first find a simple correct solution.
- Linear search and binary search; binary search requires sorted data or another proven monotone condition.
- Sorting by comparing and moving items.
- Correctness: why an algorithm cannot miss a valid answer.
- Basic growth: constant, linear, and quadratic work.
- Recursion and base cases at an introductory level.
- The idea that a data structure is a way to organize remembered information for useful operations.

**Build and compare**
- Find an item by scanning; count how many items may be inspected.
- On a sorted list, trace binary search and state why each discarded half cannot contain the answer.
- Find a pair meeting a rule with nested loops; count comparisons for increasing input sizes.
- Sort a tiny list using two simple methods; count comparisons and swaps.
- For every method, record: input size, steps that repeat, extra memory, and why it is correct.

**Ready for beginner DSA / Easy LeetCode when**
- [ ] You can restate a new problem and create your own small example.
- [ ] You can describe a brute-force solution before guessing a pattern.
- [ ] You can trace code and test ordinary, smallest, and edge cases.
- [ ] You can explain correctness and estimate time/space at a basic level.
- [ ] You can implement loops, functions, and list/string operations without copying.

If these are not ready, return to the relevant level. Do not force a jump to Medium/Hard questions.

### Level completion tracker

- [ ] Basic: Think in steps
- [ ] Level 1: Code the steps
- [ ] Level 2: Reason about collections
- [ ] Level 3: Think in algorithms

Record dates, re-solves, and lessons in the [DSA progress tracker](../supporting-materials/drills/dsa/PROGRESS.md).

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

## Skill map by prerequisite order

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

## Additional exercise bank

Use these extra exercises alongside the corresponding level above. For each task, solve a tiny example by hand, write steps in plain language, then pseudocode, code, and tests.

### Decisions and arithmetic

- Classify a number as negative, zero, or positive.
- Given three numbers, return the largest.
- Convert a number of minutes into hours and remaining minutes.
- Given a price and a fee rate, calculate the fee and final amount; state rounding assumptions.

### Repetition and accumulation

- Add all values in a list.
- Count how many values satisfy a condition.
- Find minimum and maximum in one pass.
- Calculate a running total and show the total after each item.
- Given daily returns, calculate cumulative value for a tiny sequence, stating the compounding rule.

### Searching and strings

- Find whether a target appears in a list.
- Return the first index of a target, or a clear not-found result.
- Count letters, digits, or vowels in a string.
- Check whether a string is a palindrome under a clearly stated case/space rule.
- Reverse a list or string, first using a new result and later in place.

### Compare approaches

- Count how often each value occurs, first with nested loops and later with a map.
- Determine whether two lists contain the same multiset of values.
- Find a pair meeting a simple rule using a brute-force nested loop; then describe which repeated work could be avoided.
- Sort a few values by hand using two different elementary strategies and count comparisons.

### Beyond Level 3: introductory patterns

Only after you pass the Level 3 readiness gate:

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

Keep a small notebook or use the [DSA progress tracker](../supporting-materials/drills/dsa/PROGRESS.md). Consistency and retrieval matter more than long sessions.

## Video/course reference

- Use the **direct video links in the course index and each level above**; the index is the canonical watch order.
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

Then continue to the [DSA syllabus](02-dsa-zero-ai.md), the [from-scratch DSA workbook](../supporting-materials/drills/dsa/WORKBOOK.md), and only then beginner LeetCode questions as appropriate.

## Related courses

- [Beginner DSA foundations and gentle LeetCode on-ramp](../supporting-materials/drills/dsa/FOUNDATIONS.md)
- [Data structures and algorithm patterns](02-dsa-zero-ai.md)
- [Python for quantitative research](04-python-quant.md)
- [C++ programming and performance engineering](01-cpp-low-latency.md)
- [Syllabus order and prerequisite map](README.md)
