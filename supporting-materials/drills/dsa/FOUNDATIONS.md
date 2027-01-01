# DSA Foundations: Start Before LeetCode

This is the beginner route if LeetCode problems currently feel too difficult. You do **not** need to start with interview questions. First learn to turn a small problem into precise steps, trace those steps, and write simple programs. Move to LeetCode only after the readiness checks below.

> There is no deadline for finishing this page. Repeat a week or exercise until you can explain it yourself. Videos introduce ideas; the paper exercises and implementations build the skill.

## What "logical thinking" means in programming

It is a trainable process, not a talent test:

1. **Clarify:** What information do I get, and what answer must I produce?
2. **Break down:** What smaller steps would a person follow?
3. **Order:** Which step must happen first? What repeats?
4. **Represent:** What values and state must I remember?
5. **Trace:** What happens with a tiny example, step by step?
6. **Check:** What could go wrong at boundaries or unusual inputs?
7. **Improve:** Can I reduce repeated work after the simple version is correct?

Do not begin by asking "Which LeetCode pattern is this?" Begin by understanding the task and making an example you can solve by hand.

## Direct video path

Watch in this order. The titles below are the YouTube video titles; links open the specific video.

| Order | Watch | Focus while watching |
|---:|---|---|
| 1 | [CS50x 2024 - Lecture 0 - Scratch](https://youtu.be/3LPJfIKxwWc) | Computational thinking, inputs/outputs, algorithms, pseudocode, functions, conditions, and loops. Pause and predict what each block will do. |
| 2 | [CS50x 2024 - Lecture 1 - C](https://youtu.be/cwtpLIWylAw) | Variables, expressions, conditions, loops, and translating pseudocode to a program. You may follow the ideas in C even if you later choose C++ or Python. |
| 3 | [CS50x 2024 - Lecture 2 - Arrays](https://youtu.be/4vU4aEFmTSo) | Arrays, strings, memory, and processing collections one item at a time. |
| 4 | [CS50x 2024 - Lecture 3 - Algorithms](https://youtu.be/jZzyERW7h1A) | Searching, sorting, recursion, and how to reason about running time. |
| 5 | [Visualization and Comparison of Sorting Algorithms](https://youtu.be/ZZuD6iUe3Pc) | Build a visual intuition for how sorting approaches behave; pause and predict comparisons and swaps. |

Course notes and problem sets are available on [CS50x Week 0](https://cs50.harvard.edu/x/2024/weeks/0/), [Week 1](https://cs50.harvard.edu/x/2024/weeks/1/), [Week 2](https://cs50.harvard.edu/x/2024/weeks/2/), and [Week 3](https://cs50.harvard.edu/x/2024/weeks/3/). Start with lecture examples and introductory exercises; do not jump to the hardest problem set questions.

## Before coding: a paper exercise

Try this without writing code:

> Given a list of daily temperatures, describe how to find the highest temperature.

Write:

- Input: what information is provided?
- Output: what exactly should be returned?
- Starting assumption: what value can be the current highest?
- Repeated step: what should happen for each remaining temperature?
- Trace: use `[7, 2, 9, 4]` and write the current highest after each item.
- Edge case: what if the list has one value? What if it can be empty?

Only after you can explain the steps, translate them into pseudocode and then code in your chosen language. This is the core habit: **example → steps → trace → code → tests**.

## Four-stage beginner program

Take as many days as you need for each stage.

### Stage 1: Instructions, sequencing, and tracing

**Learn**
- Inputs, outputs, and algorithms as a finite sequence of clear steps.
- Break a task into smaller actions.
- Variables as named values that can change.
- Trace a procedure on paper before running it.

**Practice without code**
- Write precise instructions for making a sandwich, sorting three cards, or finding the largest of three numbers. Ask another person to follow them literally; fix every ambiguous step.
- For a list of 4-6 numbers, trace a running total and running maximum in a table.
- Predict the output of a short sequence of assignments before evaluating it.

**Ready to continue when:** your instructions are specific enough that someone can follow them without guessing, and you can trace changing values accurately.

### Stage 2: Conditions, repetition, and functions

**Learn**
- Boolean values and comparisons.
- `if / else` decision branches.
- `for` and `while` loops; loop counters and stopping conditions.
- Functions: inputs/parameters, outputs/return values, and one clear responsibility.

**Practice**
- Classify an integer as positive, negative, or zero.
- Count how many numbers in a list meet a rule.
- Add all values in a list using a loop.
- Print a simple multiplication table.
- Write a function that converts minutes into hours and remaining minutes.
- Trace each loop iteration in a table with columns for the counter, current value, and result so far.

**Ready to continue when:** you can explain why a loop stops, what changes each iteration, and what each function returns.

### Stage 3: Lists, strings, and simple algorithms

**Learn**
- Arrays/lists and indexing; valid index ranges.
- Strings as sequences; character-by-character processing.
- Linear search, counting, minimum/maximum, and basic sorting intuition.
- Common bugs: off-by-one errors, wrong initialization, missing updates, and empty input.

**Practice**
- Find the minimum and maximum in a list.
- Count occurrences of a chosen value.
- Reverse a list into a new list; later try doing it in place.
- Check whether a word reads the same forward and backward.
- Find the first position of a value, or report that it is absent.
- Hand-trace a simple search on found-at-start, found-at-end, and absent cases.

**Ready to continue when:** you can implement a loop over a collection, state what each index means, and test the boundary cases.

### Stage 4: First algorithm reasoning

**Learn**
- Brute force: the simplest correct approach.
- Repeated work and why it affects running time.
- Basic growth intuition: constant, linear, and quadratic work.
- Arrays plus a simple dictionary/hash map conceptually: direct lookup versus scanning.
- Recursion only after you understand function calls and stopping/base cases.

**Practice**
- Compare finding a value by scanning a list with checking every pair of values.
- Count item frequencies with a straightforward nested scan, then explain what information a map would retain.
- Compare two simple sorting procedures by counting comparisons on a tiny list.
- For each method, write: number of items, repeated operations, estimated work, and extra memory.

**Ready to try beginner LeetCode when:** you can restate a prompt in your own words, make a small example, write a brute-force plan, trace it, code loops/functions/lists, and test an edge case without copying a solution.

## First tiny problems: do these before interview-style problems

Solve each in this order: explain steps on paper → write pseudocode → implement → test. These are deliberately small exercises, not a LeetCode list.

1. Given three numbers, return the largest.
2. Given a list, return its sum and count.
3. Given a list, count how many values are above a threshold.
4. Given a list and a target, say whether the target occurs.
5. Given a list, return both the minimum and maximum in one pass.
6. Given a word, count its vowels.
7. Given a word, check whether it is a palindrome.
8. Given a list, return a new list in reverse order.
9. Given a list, count how often each value occurs.
10. Given two lists, determine whether they contain the same values with the same frequencies.

For every task, test an ordinary example, the smallest valid input, duplicates, and a case where the answer is absent or false.

## Then begin LeetCode gently

When you are ready, choose a beginner problem and record your own attempt in the [LeetCode practice repository](https://github.com/Siddhantaternos/LeetCode). Use the [Quant-Finance progress bar](../../../README.md#my-leetcode-progress) as a file-count snapshot, not as a substitute for the independent reasoning checks below.

Once you pass the readiness check:

1. Choose **Easy** problems only, from arrays/strings and simple hash maps.
2. Attempt one at a time; do not open a solution or hints during your first thinking period.
3. If you cannot make progress, write exactly what is unclear. Return to the matching stage above rather than guessing code.
4. Use the [problem-solving workbook](WORKBOOK.md) once you start structured problems.
5. Save your own notes and code under [`leetcode`](leetcode), and record attempts in [`PROGRESS.md`](PROGRESS.md).
6. After a hint, close it and reimplement from memory later. Mark it `hinted` until you have independently re-solved it after a delay.

Avoid jumping directly into Medium/Hard, timed interview sets, dynamic programming, or advanced graph problems. Those become useful later, after the basic reasoning loop is comfortable.

## Choose your first language

- **C++ target:** use C++ for the small exercises and learn input/output, variables, conditions, loops, functions, `vector`, strings, and debugging. See the [C++ syllabus](../../../syllabus/01-cpp-low-latency.md).
- **Python target:** use Python to focus on problem decomposition without C++ syntax getting in the way. Learn variables, conditions, loops, functions, lists, dictionaries, and testing. See the [Python syllabus](../../../syllabus/04-python-quant.md).
- Pick one language for the first 10 exercises. The reasoning transfers; switching languages during every problem adds avoidable friction.

## Daily practice session (30-60 minutes)

1. **5 min:** write today's task in your own words.
2. **10 min:** create an example and trace a solution by hand.
3. **15-30 min:** implement only after you can describe the steps.
4. **5-10 min:** test small and edge cases; explain what failed.
5. **2 min:** record one lesson in [`PROGRESS.md`](PROGRESS.md).

If the code fails, do not randomly change lines. Find the smallest input that reproduces the failure, trace the state, and identify the first step where actual behavior differs from expected behavior.
