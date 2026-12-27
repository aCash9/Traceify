---
name: traceify
description: Generate a self-contained interactive HTML walkthrough of a feature, architecture, bug or code change. Use when someone wants to learn how code works, follow alternative outcomes, understand a diff or ask follow-up questions about specific steps.
license: MIT
---

# Traceify

Start with the feature the user named or the work just completed. Teach one concrete example from input to visible result.

## Choose the explanation

Use an explicit preference immediately. Otherwise ask once when interaction is available, using a three-option picker if possible. Ask **“What should I assume you already know?”**

1. **Teach me from scratch** (`foundations`). Assume no project or technical background. Show what the user does and sees. Explain each unfamiliar concept in everyday words before naming it. Walk a value through a worked example and explain why each step exists.
2. **Show me the architecture** (`architecture`). Assume programming knowledge but no familiarity with this project. Trace ownership, state, boundaries and handoffs between components. Explain why responsibilities live where they do.
3. **Focus on changes and impact** (`changes`). Assume the reader knows the system. Lead with the behavioral difference. Show the changed code, downstream callers, edge cases, trade-offs and evidence from tests. Skip familiar setup.

Keep investigating while waiting. If questions are unavailable or the user wants an immediate result, use architecture unless their wording implies another level. Write the walkthrough for that audience before rendering. The level field only labels the result. Never invent a diff for a change-focused request. If no baseline is available, state that limitation.

## Build the smallest useful explanation

1. Inspect relevant source, tests, session decisions and available diffs, including staged and new files. Separate unrelated work. Use current file and line references. Distinguish observed results from illustrations, label inferred motives and identify unknowns. Omit private data and secrets.
2. Write a short question as the title, a concrete setup as the scenario and a direct answer as each outcome. Give steps short verb phrases and optional captions showing values. Keep the explanation in the selected step. Use short excerpts only where helpful. Explain meaningful alternatives, reasons and costs. Link changes and decisions to affected steps.
3. Start with one ordered flow. Add a choice only if it changes the outcome or teaches a meaningful distinction. Use actors when the order of handoffs matters. Compare two paths when the contrast itself teaches the change. Never ask the user to choose a layout.
4. For a complex feature, lead with an overview. Add a named diagram only for a separate question that the overview cannot explain clearly. For example, follow “What happens on retry?” with “How is a save confirmed?”. Keep the same example throughout and link related steps across diagrams. Prefer a few readable steps per view. Collapse repeated work into one step and explain the loop there.
5. Use [the basic input](examples/traceify.json) or [the multi-diagram example](examples/orders.json). Run `python3 <skill-dir>/scripts/render.py <input.json> <output.html>`. Keep one-off input in a temporary location. Verify the generated file, each outcome, source references and any cross-links. Return a link and mention **Copy agent prompt**.

## Data contract

Use plain text. Set `level` to the chosen value. Keep globally unique section IDs. A simple `flow` needs no layout fields. Optional `diagrams` contains objects with a short `title` and `paths`. Each path has a `label`, `outcome` and ordered `steps` of existing section IDs. Cover all flow steps. Reuse the same ID for the same shared step. Give distinct events distinct IDs.

- Multiple paths become selectable scenarios. Shared starts can branch visually. Crowded paths or paths that rejoin are shown one at a time.
- Set `actor` on every step of a path to show a sequence across two or more participants.
- Set `compare: true` on a diagram for two simultaneously visible paths with distinct IDs. Label them Before and After or equivalent. Ordinary changes can simply use before and after fields.
- Optional `related` IDs connect steps, changes and decisions. A pasted reference ends in the section ID. Verify its sources against the current checkout before answering.
