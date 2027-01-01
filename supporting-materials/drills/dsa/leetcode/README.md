# Personal LeetCode Solutions

This directory is a place to version **your own implementations** of problems you work on through LeetCode. It is not a LeetCode fork, mirror, or copy of LeetCode content.

My active solutions are maintained in the separate [LeetCode practice repository](https://github.com/Siddhantaternos/LeetCode). The green progress bar in the [Quant-Finance README](../../../../README.md#my-leetcode-progress) reflects unique numbered Markdown problem files in that repository; it does not read private account statistics or verify accepted submissions.

## Save each problem

For a problem you choose:

1. Copy [`problem-notes.md`](../templates/problem-notes.md) to the pattern directory, then rename it using the problem number and slug.
2. Record the judge URL, a short paraphrase, your approach, complexity, tests, mistakes, and re-solve dates.
3. Write the implementation yourself in C++ or Python. Match the judge's required function signature.
4. Do not copy the full prompt, examples, editorial, or other users' solutions into this repository.
5. Submit on the judge, update [`PROGRESS.md`](../PROGRESS.md), and commit your work when you are ready.

Example pair:

```text
arrays-hashing/
├── 0001-two-sum.cpp
└── 0001-two-sum.md
```

Keep code and notes adjacent. If a problem uses multiple important patterns, choose the main technique and mention the others in the notes. If you have not identified the pattern, use `mixed-practice/` and leave your guess blank until after the attempt.

## Pattern folders

- `arrays-hashing/`
- `two-pointers/`
- `sliding-window/`
- `binary-search/`
- `stack-queue/`
- `linked-list/`
- `trees/`
- `heap/`
- `graphs/`
- `backtracking/`
- `greedy/`
- `dynamic-programming/`
- `mixed-practice/`

## Publish your progress

From the repository root, for example:

```powershell
git add supporting-materials/drills/dsa/leetcode supporting-materials/drills/dsa/PROGRESS.md
git diff --staged
git commit -m "Add DSA practice: problem-slug"
git push
```

Git records your own solution history, while LeetCode remains the place where you read the prompt and run the judge. Check staged changes before pushing. Never commit credentials, private datasets, or copied platform content.
