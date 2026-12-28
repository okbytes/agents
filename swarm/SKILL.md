---
name: swarm
description: "Run a multi-stage agent swarm for broad research, audits, or reviews: optional pre-scout, parallel cheap workers on disjoint angles, one strong synthesis pass, and optional post-review spikes."
---

# Swarm

Spend cheap parallel compute for breadth across **disjoint** angles, then one strong lossless pass for truth. Run the whole pipeline in one script if you can script agents; otherwise have subagents write their reports to disk and return only the paths. Without subagents, work through the angles yourself, one at a time, and write a report for each.

Keep all reports in a scratch directory outside the repo so worker dumps don't bloat the main session. If a worker can't write files, save its full reply there yourself.

Use a fast, cheap model for workers and a strong one for synthesis when you have a choice. With only one model, still run every stage on it.

## Pipeline (Stage 0 and Stage 3 are optional; **never skip Stage 2**)

1. **Stage 0 — Optional pre-scout (walking in cold):** When you don't yet know what the real tracks are, run 3–5 quick read-only scouts on a fast, cheap model to map the terrain, then turn their findings into the concrete list of disjoint tracks for Stage 1.
2. **Stage 1 — Parallel deep swarm (`0`–`30` workers):** Scale worker count to real unknowns (skip the swarm when a few files or one query settle it). Workers are read-only apart from their reports. Run them in parallel on a fast, cheap model across non-overlapping lenses: prior art & postmortems, primary source & specs, correctness & edge cases, simplify / delete half, API & boundaries, adversarial / negative search, live data & economics, physical floor, hot-path perf & UX torture, or 1–2 wildcards. Write every raw report to disk (`<scratch>/worker-<name>.md`).
3. **Stage 2 — One lossless strong pass:** Run this pass as a subagent when you can so raw reports stay out of the main session. Give **one strong model** the file paths without summarizing or pre-filtering anything first, and tell it to read every report in full. Have it spot-check high-impact fast-worker claims against real files/numbers and emit the synthesis (plus, when relevant, a structured list of open hypotheses or spikes to test).
4. **Stage 3 — Optional post-review verification / prototype / profile swarm:** When Stage 2 surfaces load-bearing guesses, risky fixes, or performance claims, fan out another parallel swarm to run cheap spikes, prototypes, benchmarks, or profiles against the real system. If measurements contradict the synthesis, feed the results back to the strong model once to revise. Stop as soon as nothing real turns up.

## Rules

- **Keep worker outputs compact:** Concrete numbers, `file:line` or URLs, and contradictions up front; leave raw dumps on disk.
- **Respect runtime limits:** Batch workers within concurrency and total-call caps; collect each result independently so one failure never drops the batch.
- **Never pre-filter for the strong pass:** Pass the complete worker outputs so the synthesis catches contradictions.
- **Never report unverified fast-worker claims:** Even for a 1-worker lookup or scorecard, never echo a fast worker's numbers, quotes, or comparisons straight to the user without gating them through the strong pass or verifying the raw source files yourself.
