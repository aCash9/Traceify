# Traceify

Review what your coding agent changed before you merge. Traceify turns a development session into a single interactive HTML file so you can trace the code, weigh the trade-offs and spot simpler solutions.

[Explore the demo](#example-review) · [Example prompts](#example-prompts) · [How it works](#how-it-works)

## Install and use

With Git, Node.js and npm installed, run the [Skills CLI](https://github.com/vercel-labs/skills) from your project directory. Choose your coding agent when prompted.

```sh
npx skills add aCash9/traceify --skill traceify
```

After your agent finishes a feature, fix or refactor, send this in the same conversation.

> $traceify

You’ll get a link to a single HTML file. Start with the summary, expand **Review the implementation** to weigh the trade-offs, then select a step to inspect the code. You can use **Copy agent prompt** to challenge a decision in the original chat.

<details>
<summary>Other installation options</summary>

Install for Codex across all your projects.

```sh
npx skills add aCash9/traceify --skill traceify -a codex -g -y
```

Or install from an existing local checkout using its absolute path.

```sh
npx skills add /absolute/path/to/traceify --skill traceify
```

</details>

Generating a review requires Python 3 and an agent with access to the project. Reading one only requires a browser with JavaScript enabled. You can also point it directly at [SKILL.md](skills/traceify/SKILL.md) with the rest of the skill folder intact.

## What to look for in a review

- **Scope.** What changed across the session? Which parts were already there? What remains unfinished?
- **Behavior.** Follow a real input through the old and new code. See where responsibilities moved and which callers are affected.
- **Decisions.** Why introduce this library, background task or database table? Would a smaller change meet the same requirements?
- **Cost.** Find work added per screen update, request or retry. See which costs were measured and which still need investigation.
- **Confidence.** See what the agent tested, what failed and which assumptions you should check before merging.

A small bug fix might need one path and a regression check. A larger session can group independent changes into separate diagrams. You can narrow the review to a specific feature or diff.

## Example review

[Open the Spring Boot demo file](examples/orders.html) on GitHub, choose **Download raw file**, then open the downloaded HTML in your browser with JavaScript enabled. The demo runs offline.

In this fictional session, an agent changed checkout retries across a mobile client, a Spring Boot endpoint and PostgreSQL. Start in **API responses**. Switch from **Same key, same cart** to **Same key, edited cart** to see why the second request returns a conflict.

![Traceify highlighting the API branch that rejects a changed cart](docs/screenshots/responses.png)

The bigger decision is whether the fix needs a separate database table. Expand **Review the implementation** to compare the two designs. Then open **Concurrent retries** to see what happens when two requests arrive together.

![Traceify comparing order creation before and after retry protection](docs/screenshots/comparison.png)

## Example prompts

When your preferred depth is unclear, the agent asks which explanation you want. You can also choose in your request.

| Starting point | Try asking |
| --- | --- |
| **Teach me from scratch** | $traceify Explain the cache you added today. Walk me through opening the same product twice. |
| **Show me the architecture** | $traceify Review the sync changes from this session. Where does pending work live now, and what happens if I close the app? |
| **Focus on changes and impact** | $traceify Review the bug fix. Could we reuse the existing validator? Show the callers and checks that would settle it. |

The agent writes the explanation for that audience. You can switch between light and dark mode in the HTML. To change the teaching depth, ask the agent to regenerate it.

## How it works

The [skill instructions](skills/traceify/SKILL.md) and [review guide](skills/traceify/references/review.md) direct the agent to reconcile the conversation with commits, local changes, source files and test evidence. If session history is missing, the agent should flag uncertain attribution. The [renderer](skills/traceify/scripts/render.py) checks section references and embeds the data and [UI](skills/traceify/assets/walkthrough.html) in one HTML file.

A simple feature gets a single path. Alternative outcomes can branch. Handoffs between components become a sequence diagram. A change can show both versions together. Larger walkthroughs can combine diagrams under separate questions. On small screens, steps stack vertically.

**A walkthrough is a snapshot.** Changing a scenario explores an authored path. It does not execute your application or measure runtime behavior. Verify important claims against the code and regenerate the walkthrough when the implementation changes.

**Review before sharing.** The file contains the full walkthrough, including collapsed snippets and source paths. Keep private examples outside the repository or in the ignored `walkthroughs/` directory. Copying a prompt puts text on your clipboard for you to paste into chat.

## Render an example locally

From the repository root, run either command and open the resulting HTML file.

```sh
python3 skills/traceify/scripts/render.py skills/traceify/examples/traceify.json overview.html
python3 skills/traceify/scripts/render.py skills/traceify/examples/orders.json orders.html
```

Start with [a three-step walkthrough](skills/traceify/examples/traceify.json) or inspect [the full API example](skills/traceify/examples/orders.json). The [data contract](skills/traceify/SKILL.md#data-contract) explains how to connect paths, actors and decisions.

## Contribute

[Report an issue](https://github.com/aCash9/traceify/issues) with a small, anonymized example and the expected result. For layout issues, include your browser and screen width. Keep examples free of credentials and proprietary code.

For changes to the template or renderer, regenerate the checked-in demo and run the tests.

```sh
python3 skills/traceify/scripts/render.py skills/traceify/examples/orders.json examples/orders.html
python3 -m unittest discover -s tests -v
```

Check the affected paths in both themes and at phone width. Include screenshots for visible UI changes.

## License

[MIT](LICENSE) © 2026 Akash Srivastava
