# DSA Practice Lab

This folder is your personal, from-scratch problem-solving workspace. If you are new to programming or find LeetCode overwhelming, begin with [`FOUNDATIONS.md`](FOUNDATIONS.md)—it starts with logical decomposition and tiny exercises, then introduces coding and DSA gradually. LeetCode comes later, once you are ready.

Use LeetCode or another judge to choose problems, then keep **your own reasoning notes and implementations** here so your learning history lives beside the quant-finance roadmap.

My active solutions are in the separate [LeetCode practice repository](https://github.com/Siddhantaternos/LeetCode), with notes and solution code mirrored in the repository's top-level [`LeetCode/` folder](../../../LeetCode/README.md). The mirror omits full problem statements and examples, and uses Windows-safe filenames; follow its source links for the original prompts. The progress bar on the [main roadmap](../../../README.md#my-leetcode-progress) counts unique numbered Markdown files in the original repository toward 100; it is not an official accepted-submission count.

> This is not a copy or fork of LeetCode's platform or problem library. Do not copy full problem statements, editorials, examples, or other protected content into this repository. Record the problem title/URL, constraints in your own words, your reasoning, and code you wrote yourself; respect each site's terms.

## A simple loop

1. If you are a beginner, complete the readiness checks in [`FOUNDATIONS.md`](FOUNDATIONS.md) before starting interview-style problems.
2. Pick a problem that fits the current pattern in [`02-dsa-zero-ai.md`](../../../syllabus/02-dsa-zero-ai.md).
3. Read [`WORKBOOK.md`](WORKBOOK.md) before coding. Spend the first attempt thinking on paper or in a blank file.
4. Make one folder per problem using the note template in [`templates/problem-notes.md`](templates/problem-notes.md).
5. Put your implementation in the matching pattern folder under [`leetcode/`](leetcode/).
6. Update [`PROGRESS.md`](PROGRESS.md), including re-solve dates and whether you used a hint.
7. Commit your own work regularly so GitHub becomes a visible record of what you can explain and implement.

## Folder layout

```text
dsa/
├── README.md                 This index
├── FOUNDATIONS.md            Beginner path before LeetCode
├── WORKBOOK.md               Step-by-step reasoning method
├── PROGRESS.md               Attempt and spaced-repetition tracker
├── templates/
│   └── problem-notes.md      Copy once for each problem
└── leetcode/
    ├── arrays-hashing/
    ├── two-pointers/
    ├── sliding-window/
    ├── binary-search/
    ├── stack-queue/
    ├── linked-list/
    ├── trees/
    ├── heap/
    ├── graphs/
    ├── backtracking/
    ├── greedy/
    └── dynamic-programming/
```

### File naming

Use the judge's problem number when available, followed by its short slug and language:

```text
0001-two-sum.cpp
0200-number-of-islands.cpp
0001-two-sum.py
```

For each problem, keep a matching reasoning note, for example `0001-two-sum.md`. If you are unsure which pattern applies, save it in `mixed-practice/` or leave the pattern undecided in your notes; identifying the pattern is part of the exercise.

## GitHub practice

Work in your local repository, then use small commits to publish your progress:

```powershell
git status
git add supporting-materials/drills/dsa
git commit -m "Add DSA practice: problem slug"
git push
```

You can make one commit per problem or one per focused study session. Do not include passwords, API keys, private datasets, or copied content. Before pushing, inspect `git diff --staged` and make sure the commit contains only what you intend to publish.

## What counts as progress?

- You can restate the problem and constraints without reading a solution.
- You can describe the brute-force baseline and its complexity.
- You can justify the key observation or data structure.
- You can explain correctness and test important edge cases.
- You can reproduce the solution after a delay without copying.
- You can recognize when the same idea applies to a different-looking problem.

See the [full DSA syllabus](../../../syllabus/02-dsa-zero-ai.md) for topic order and resources, and the [DSA mistake log](../../logs/dsa-mistake-log.md) for recurring failure modes.
