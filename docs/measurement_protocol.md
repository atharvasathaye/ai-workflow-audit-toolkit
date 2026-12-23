# Measurement protocol

How to time a team's recurring tasks with and without a coding assistant, so the comparison is fair enough to act on.

## Tasks

Pick 15 tasks that come up every sprint, three from each group. Skip rare one-off debugging; it can't be compared.

| Group | Examples |
|---|---|
| Scaffolding | REST controller boilerplate, test setup, migration shells |
| Documentation | PR descriptions, docstrings, release notes |
| Refactoring | classes to dataclasses, pulling out repeated logic, renames across files |
| Project management | bug triage, acceptance criteria, dependency mapping |
| Context gathering | finding the right file, reading a legacy function, summarizing the sprint |

## Design

1. **Sprint 1, manual.** Each task is done by hand and timed.
2. **Sprint 2, assisted.** Similar but different tasks from the same groups are done with the assistant. Using different tasks avoids the second attempt being faster just because it is the second attempt.
3. **Sprint 3, assisted with context.** Same as sprint 2, with the MCP server in `mcp_server/` giving the assistant the sprint backlog.

## What gets recorded

One row per task in `data/audit_results.csv`:

| Column | Meaning |
|---|---|
| Baseline Time (mins) | start of the task to PR opened or ticket updated, by hand |
| Tool-Assisted Time (mins) | the same, with the assistant |
| Rework Rate (%) | share of the assistant's output that had to be corrected |
| Net-Negative Flag | the assisted attempt took longer than doing it by hand |
| Quality Score (1-5) | 1 unusable, 5 ready to merge without edits |

`dashboard/app.py` reads that file and reports time saved, rework and the net-negative tasks.

## Limits

- Sprints run in order, so anything else that changes between sprints (team, workload, the codebase) is mixed into the result.
- Fifteen tasks is enough to see large differences by group, not small ones.
- Quality is self-scored by the person who did the task.

The CSV in this repo is mock data written to show how the dashboard reads; it is not a measurement.
