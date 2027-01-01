# Supporting materials

The root is kept focused on the main guide, projects, syllabus, and LeetCode solutions. The rest of the learning resources live here, grouped by their original purpose:

- [`CAREERS.md`](CAREERS.md) — role profiles and employer examples.
- [`ROADMAP.md`](ROADMAP.md) — study sequence and weekly plan.
- [`drills`](drills) — beginner foundations, reasoning workbook, and practice templates.
- [`logs`](logs) — mistake, measurement, outreach, and review logs.
- [`assets`](assets) — roadmap artwork and the LeetCode progress bar.
- [`scripts`](scripts) — progress-bar generator.
- [`.github`](.github) — archived workflow and pull-request template.
- [`LICENSE`](LICENSE) and [`LICENSE-MIT`](LICENSE-MIT) — license texts for repository materials.

The LeetCode progress bar is updated manually now that the workflow configuration is grouped here. From the repository root, run:

```powershell
python supporting-materials/scripts/update_leetcode_progress.py
```

Commit the regenerated `supporting-materials/assets/leetcode-progress.svg` to publish the updated bar.
