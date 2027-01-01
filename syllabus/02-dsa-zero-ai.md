# Data Structures, Algorithms, and Interview Patterns

DSA supports technical interviews and reliable engineering. Learn to choose a data structure from the workload, prove why an algorithm works, and explain its time and space costs. The goal is understanding and transfer—not a leaderboard count.

> **If LeetCode feels too advanced:** pause here and complete the [DSA Foundations beginner path](../supporting-materials/drills/dsa/FOUNDATIONS.md) first. It starts with decomposition, tracing, conditions, loops, and tiny original exercises before interview-style problems.

For worked practice, see the [LeetCode solutions repository](https://github.com/Siddhantaternos/LeetCode). Its file-based progress is shown in the [main roadmap](../README.md#my-leetcode-progress); use the reasoning and re-solve criteria below to measure mastery, not just file count.

## What is mandatory?

- **All learners:** logical decomposition, tracing, edge-case thinking, and basic complexity intuition.
- **Quant developer / backend / software engineering interviews:** DSA is a core requirement. Master the standard structures, algorithms, correctness arguments, and complexity analysis.
- **Research / ML:** core arrays, strings, maps, sorting/searching, and complexity are important for programming and interviews; depth beyond that depends on role.
- **Quant trading:** reasoning and probability may matter more than a broad coding-pattern catalog; coding expectations differ by firm.

Do not treat every advanced structure below as mandatory. Core interview patterns come first; specialized structures are optional until a role or project requires them.

## Prerequisites

Before interview-style questions, be able to write variables, conditions, loops, functions, and simple list/string operations. If not, begin with [DSA Foundations](../supporting-materials/drills/dsa/FOUNDATIONS.md). Then proceed through this syllabus in order.

## Core concepts to master

- Big-O, Big-Theta, and Big-Omega; worst, average, and amortized analysis.
- Correctness: invariants, induction, preconditions/postconditions, and termination.
- Recursion, iteration, and call-stack behavior.
- Space complexity, memory constraints, and input-size estimation.
- Testing: empty, singleton, duplicate, sorted, reverse-sorted, extreme, and malformed input.

**Must master for coding interviews:** translate constraints into feasible complexity; explain correctness; test edge cases; implement basic loops, functions, arrays, strings, and hash maps without copying.

## Pattern syllabus

| Order | Pattern | Core ideas and representative problems |
|---:|---|---|
| 1 | Arrays, strings, and hashing | Frequency maps, prefix sums, sorting, grouping, deduplication, anagrams, subarray sums |
| 2 | Two pointers | Sorted inputs, opposing pointers, partitioning, in-place removal, pair/triplet sums |
| 3 | Sliding window | Fixed and variable windows, monotonic constraints, frequency tracking |
| 4 | Binary search | Lower/upper bound, search on answer, monotone predicates, overflow-safe midpoints |
| 5 | Stacks and queues | Parentheses, expression parsing, monotonic stack, next-greater element, deque |
| 6 | Linked lists | Reversal, cycle detection, merge, pointer invariants; understand when arrays are preferable |
| 7 | Trees and BSTs | Traversal, recursion, BFS, depth/height, validation, lowest common ancestor, serialization |
| 8 | Heaps and priority queues | Top-k, k-way merge, scheduling, streaming median, event simulation |
| 9 | Graphs | Representations, BFS/DFS, connected components, topological sort, shortest paths, union-find, spanning trees |
| 10 | Backtracking | Subsets, permutations, combinations, constraint pruning, state restoration |
| 11 | Greedy algorithms | Exchange arguments, interval scheduling, sorting by invariant, counterexample testing |
| 12 | Dynamic programming | State definition, recurrence, base cases, evaluation order, memoization, 1D/2D/knapsack/subsequence |
| 13 | Advanced structures (optional) | Tries, Fenwick/segment trees, LRU cache, disjoint set union, order-statistic concepts |

## Role-specific emphasis

- **Quant developer:** implement and analyze standard structures; know maps, heaps, queues, graphs, memory costs, and practical C++ STL behavior.
- **Quant researcher / ML:** DSA fundamentals plus array/vectorized data operations, sorting, search, numerical computation, and basic graph concepts.
- **Quant trader:** timed reasoning, expected-value problems, combinatorics, and simple algorithmic thinking; coding expectations vary by firm.
- **Backend engineering:** graphs, trees, hashing, heaps, complexity, concurrency-aware designs, and API/data-model trade-offs.

## Practice protocol

Use the full [`DSA reasoning workbook`](../supporting-materials/drills/dsa/WORKBOOK.md) for a repeatable, from-scratch approach and [`DSA progress tracker`](../supporting-materials/drills/dsa/PROGRESS.md) to plan spaced re-solves.

1. Restate the input, output, constraints, and edge cases.
2. Spend 10-20 minutes forming an approach before looking for hints.
3. Write a brute-force solution and analyze it.
4. Identify the bottleneck; choose a structure or invariant that improves it.
5. Implement from a blank file, then test edge cases.
6. Explain correctness and complexity out loud.
7. Record time, approach, and exact error in [`dsa-mistake-log.md`](../supporting-materials/logs/dsa-mistake-log.md).
8. Re-solve difficult or hinted problems after roughly 3 and 14 days.

Using an editorial after a serious attempt is a learning tool. Close it before re-implementing; do not count a copied solution as independent mastery.

## Core pattern order

A useful first pass is careful practice in the following order. Move on when you can explain when the pattern applies and when it does not. Problem counts are suggestions, not mastery criteria.

| Pattern | Suggested first-pass range |
|---|---:|
| Arrays / hashing | 10-15 |
| Two pointers / sliding window | 10-15 combined |
| Binary search | 6-10 |
| Stack / queue | 6-10 |
| Trees / heaps | 12-18 combined |
| Graphs | 10-15 |
| Greedy / backtracking | 6-10 combined |
| Dynamic programming | 10-15 |

### Advanced patterns (after core)

Tries, Fenwick/segment trees, advanced shortest paths, strongly connected components, network flow, advanced dynamic programming, and specialized range-query structures are **role/project-specific**. Learn them after the basic graph/tree/DP patterns and only when a target role or project calls for them.

Do not move on just because you reached a number. For each core pattern, be able to identify it in a new problem and explain why it applies.

## Videos and practice resources

- [MIT 6.006 Introduction to Algorithms, Spring 2020 - video playlist](https://www.youtube.com/playlist?list=PLUl4u3cNGP63EdVPNLG3ToM6LaEUuStEY)
- [MIT 6.006 course materials, lecture notes, and assignments](https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-spring-2020/)
- [NeetCode Roadmap](https://neetcode.io/roadmap) - curated pattern practice.
- [CSES Problem Set](https://cses.fi/problemset/) - structured implementation practice.
- [VisuAlgo](https://visualgo.net/en) - visualizations; use them to check intuition, then implement yourself.

## Completion evidence

- Implement representative patterns without copied code.
- Explain correctness and complexity.
- Have tests for edge cases and a mistake log with successful re-solves.
- Be able to compare two reasonable approaches and their trade-offs.

Keep your own implementations and reasoning notes under [`leetcode`](../supporting-materials/drills/dsa/leetcode). The practice folder intentionally does not mirror or redistribute problem statements.
