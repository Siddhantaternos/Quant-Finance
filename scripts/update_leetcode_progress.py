import json
import re
from pathlib import Path, PurePosixPath
from urllib.request import Request, urlopen


REPOSITORY = "Siddhantaternos/LeetCode"
GOAL = 100
TREE_URL = f"https://api.github.com/repos/{REPOSITORY}/git/trees/main?recursive=1"
OUTPUT = Path(__file__).resolve().parents[1] / "assets" / "leetcode-progress.svg"


def fetch_problem_ids():
    request = Request(
        TREE_URL,
        headers={
            "Accept": "application/vnd.github+json",
            "User-Agent": "Quant-Finance-progress-dashboard",
            "X-GitHub-Api-Version": "2022-11-28",
        },
    )
    with urlopen(request, timeout=30) as response:
        payload = json.load(response)

    tree = payload.get("tree")
    if not isinstance(tree, list):
        raise RuntimeError("GitHub returned an unexpected repository tree; refusing to publish a misleading count.")
    if payload.get("truncated"):
        raise RuntimeError("GitHub truncated the LeetCode repository tree; refusing to publish an incomplete count.")

    problem_ids = set()
    for entry in tree:
        if entry.get("type") != "blob":
            continue
        filename = PurePosixPath(entry["path"]).name
        if not filename.lower().endswith(".md"):
            continue
        match = re.match(r"^(\d+)\.", filename)
        if match:
            problem_ids.add(int(match.group(1)))
    return problem_ids


def build_svg(solved, goal):
    percent = min(100, solved * 100 // goal)
    bar_width = 700 * percent // 100
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="760" height="112" viewBox="0 0 760 112" role="img" aria-labelledby="title description">
  <title id="title">LeetCode practice progress: {solved} of {goal} problems</title>
  <desc id="description">{percent}% of the repository practice goal completed</desc>
  <rect x="1" y="1" width="758" height="110" rx="12" fill="#ffffff" stroke="#d0d7de"/>
  <text x="24" y="34" fill="#1f2328" font-family="Arial, sans-serif" font-size="18" font-weight="700">LeetCode practice progress</text>
  <text x="736" y="34" fill="#57606a" font-family="Arial, sans-serif" font-size="15" text-anchor="end">{solved} / {goal} problems</text>
  <rect x="24" y="52" width="700" height="18" rx="9" fill="#eaeef2"/>
  <rect x="24" y="52" width="{bar_width}" height="18" rx="9" fill="#2da44e"/>
  <text x="24" y="94" fill="#57606a" font-family="Arial, sans-serif" font-size="13">Unique numbered Markdown problem files in the linked repository</text>
  <text x="736" y="94" fill="#1a7f37" font-family="Arial, sans-serif" font-size="13" font-weight="700" text-anchor="end">{percent}%</text>
</svg>
'''


def main():
    solved = len(fetch_problem_ids())
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(build_svg(solved, GOAL), encoding="utf-8")
    print(f"Updated {OUTPUT.relative_to(OUTPUT.parents[1])}: {solved}/{GOAL} ({min(100, solved * 100 // GOAL)}%)")


if __name__ == "__main__":
    main()
