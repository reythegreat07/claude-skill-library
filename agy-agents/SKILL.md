---
name: agy-agents
description: Delegate tasks to several Antigravity (agy CLI) agents in parallel to save Claude usage, reading only their final answers. Use when the user asks to use agy, Antigravity or Gemini subagents, or to offload large, independent or repetitive work.
---

# agy agents

Claude plans and writes the prompts. agy agents do the work. Claude reads only the final report.

Agents run with `--dangerously-skip-permissions`: they run commands and change or delete files without asking. A worktree keeps their normal edits apart, but does not stop them reaching the rest of the computer. Never give them tasks that touch production, payments, secrets or anything that cannot be undone.

## When
Use for large, self-contained work: writing tests, repetitive edits across many files, research, boilerplate. Do small edits yourself: briefing costs more than doing.

## Steps
1. Split the work into tasks that touch different files.
2. Write each prompt so it stands alone: goal, files, constraints, what done looks like, how to check it. The agent has not seen this conversation. Do not paste file contents; name the paths.
3. Agents start from the last commit and do not see uncommitted changes. Say so to the user if that matters.
4. Put the tasks in a JSON file in a temporary folder:
   `[{"name": "tests", "prompt": "..."}, {"name": "docs", "prompt": "..."}]`
5. Run it in the background (`run_in_background`), and wait for the completion notice:
   `python -I <this skill's folder>/scripts/run_agents.py tasks.json --repo <project>`
6. Read only what the script prints.

## Saving usage
- Do not open the logs, poll, or read the agents' files or diffs to follow along. For a failed task, read at most the last 20 lines of its log.
- `agy models` lists models; set `"model"` or `"effort"` per task if needed.

## Bringing the work in
A report is a claim, not proof. Run the project's tests or build in the worktree and read only the result. Then apply one worktree at a time:
`git -C <worktree> add -A`, then `git -C <worktree> diff --cached --binary HEAD` piped to `git -C <project> apply --3way`
Use Git Bash for the pipe. Tell the user the changes were not reviewed line by line. Remove each applied worktree with `git -C <project> worktree remove --force <worktree>`.
