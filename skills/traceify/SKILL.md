---
name: traceify
description: Help developers review what their coding agent implemented in a session. Generate an interactive HTML walkthrough of changes, architecture, decisions, simpler alternatives, overhead and verification. Use after features, fixes or refactors, for a scoped diff or to understand an existing system.
license: MIT
---

# Traceify

Help the developer decide whether to keep, simplify or revisit the implementation. A bare `$traceify` covers all material work in this session. Respect a narrower request. For an architecture-only tour, describe the current system without inventing a change history.

## Review before teaching

For session or diff reviews, read [the review guide](references/review.md). Reconstruct the intended outcome and baseline, then inventory the final changes by behavior. Compare the session record with commits, local edits and tests. Identify attribution gaps. Never treat the entire working tree as the agent’s work.

For each material change show what used to happen, what now happens, where the logic lives and who is affected. Identify any shift in responsibility, technology or execution context. Explain the actual reason when documented. Label inferences. Evaluate a simpler approach against the same requirements, including when it would suffice. Account for extra work, failure modes and verification gaps. State when measurements are unavailable.

Cover the same material changes at every level. Adjust vocabulary and depth. A small fix may need only one worked example.

## Choose the explanation

Use an explicit preference immediately. Otherwise ask once when interaction is available, using a three-option picker if possible. Ask **“What should I assume you already know?”**

1. **Teach me from scratch** (`foundations`). Assume no project or technical background. Show what the user does and sees. Explain each unfamiliar concept in everyday words before naming it. Walk a value through a worked example and explain why each step exists.
2. **Show me the architecture** (`architecture`). Assume programming knowledge but no familiarity with this project. Trace ownership, state, boundaries and handoffs between components. Explain why responsibilities live where they do.
3. **Focus on changes and impact** (`changes`). Assume the reader knows the system. Lead with the behavioral difference. Show the changed code, downstream callers, edge cases, trade-offs and evidence from tests. Skip familiar setup.

Keep investigating while waiting. If questions are unavailable or the user wants an immediate result, use architecture unless their wording implies another level. Write the walkthrough for that audience before rendering. The level field only labels the result. Never invent a diff for a change-focused request. If no baseline is available, state that limitation.

## Build the smallest useful explanation

1. Inspect relevant source, tests, session decisions and available diffs, including staged and new files. Separate unrelated work. Use current file and line references. Distinguish observed results from illustrations, label inferred motives and identify unknowns. Omit private data and secrets.
2. Name the work in the title. Lead with a one- or two-sentence `summary` of the behavior change and main implication. Use `scenario` for a concrete illustration. Each outcome explains one path. Give steps short verb phrases and optional captions showing values. Keep the explanation in the selected step. Use short excerpts only where helpful. Explain meaningful alternatives, reasons and costs. Link changes and decisions to affected steps.
3. Start with one ordered flow. Add a choice only if it changes the outcome or teaches a meaningful distinction. Use actors when the order of handoffs matters. Compare two paths when the contrast itself teaches the change. Never ask the user to choose a layout.
4. For multiple changes, use a named diagram for each independent behavior. For a complex feature, add a diagram when the overview cannot explain a consequential decision clearly. For example, follow “What happens on retry?” with “How is a save confirmed?”. Keep the example consistent within each feature and link related steps across diagrams. Prefer a few readable steps per view. Collapse repeated work into one step and explain the loop there.
5. Use [the basic input](examples/traceify.json) or [the multi-diagram example](examples/orders.json). Run `python3 <skill-dir>/scripts/render.py <input.json> <output.html>`. Keep one-off input in a temporary location. Verify the generated file, each outcome, source references and any cross-links. Check that every material change is accounted for. Return the link with a brief recap, the most important review point and verification limits. Mention **Copy agent prompt**.

## Data contract

For a change review include a top-level `review` object. Write short plain-text fields `scope` (what changed and what is excluded), `rationale` (why this approach), `cost` (extra work and when), `alternative` (simpler option and its limits) and `evidence` (checks and unknowns). Omit irrelevant fields. Put specifics in the affected step’s `before`, `after`, `rationale`, `tradeoff`, `sources` and optional `code`. Use linked decisions for deeper analysis.

Use plain text. Set `level` to the chosen value. Keep globally unique section IDs. A simple `flow` needs no layout fields. Optional `diagrams` contains objects with a short `title` and `paths`. Each path has a `label`, `outcome` and ordered `steps` of existing section IDs. Cover all flow steps. Reuse the same ID for the same shared step. Give distinct events distinct IDs.

- Multiple paths become selectable scenarios. Shared starts can branch visually. Crowded paths or paths that rejoin are shown one at a time.
- Set `actor` on every step of a path to show a sequence across two or more participants.
- Set `compare: true` on a diagram for two simultaneously visible paths with distinct IDs. Label them Before and After or equivalent. Ordinary changes can simply use before and after fields.
- Optional `related` IDs connect steps, changes and decisions. A pasted reference ends in the section ID. Verify its sources against the current checkout before answering.
