# Traceify

Turn a feature, bug fix or pull request into an interactive code walkthrough. Traceify is an [Agent Skill](https://agentskills.io/specification) that helps your coding agent explain what happens, why it happens and where to find it in the code.

> My checkout timed out. If the app retries, could it create two orders?

![Light mode showing four API outcomes with the changed-cart conflict selected and explained](docs/screenshots/responses.png)

**[Download the interactive demo](https://raw.githubusercontent.com/aCash9/Traceify/main/examples/orders.html)** · [Install](#install) · [Example prompts](#example-prompts) · [Contribute](#contribute)

Save the demo as `orders.html` and open it in a browser. If you see source text, use **Save Page As**. The file works offline with JavaScript enabled. You don't need a running backend, an agent or Python to explore it.

## Try a real question

The demo uses a fictional Spring Boot order service. The server saved order 842, but the phone never received the reply. What happens next?

1. Open **What changed?** to compare the old and new endpoints.
2. Under **API responses**, switch from **Same key, same cart** to **Same key, edited cart**. Watch the result change from a replayed confirmation to a conflict.
3. In **Concurrent retries**, make the first call roll back. Follow the second request through the database transaction.
4. Select a step and open **See code**. Use **Copy agent prompt** to bring the step, context and source references back to your chat.

![Dark mode comparing duplicate orders before the change with a replayed confirmation after it](docs/screenshots/comparison.png)

## Install

From your project directory, run the [Skills CLI](https://github.com/vercel-labs/skills) with Node.js and npm installed.

```sh
npx skills add aCash9/Traceify --skill traceify
```

Choose your coding agent and installation scope when prompted. For a user-wide Codex installation, use this command.

```sh
npx skills add aCash9/Traceify --skill traceify -a codex -g -y
```

If the repository is private, you need GitHub access. You can also install from a local checkout by replacing `aCash9/Traceify` with the absolute path to the repository.

Open your project in Codex and try this prompt.

> $traceify Walk me through the feature we just built. Show me what happens when the request fails.

The agent needs access to your project and Python 3 to generate walkthroughs. The renderer uses only the Python standard library. If your agent does not use the Skills CLI, point it at [SKILL.md](skills/traceify/SKILL.md) and keep the skill folder intact.

## Example prompts

When your preferred depth is unclear, the agent asks which explanation you want. You can also choose in your request.

| Starting point | Try asking |
| --- | --- |
| **Teach me from scratch** | $traceify I’m new to caching. Show me what happens the first and second time I open a product. Explain each term as we go. |
| **Show me the architecture** | $traceify Follow a note from an offline edit to the server. Who owns the pending change, and what if another device edits it? |
| **Focus on changes and impact** | $traceify Compare this branch with main. Which clients are affected by the new validation, and which tests cover it? |

The agent writes the explanation for that audience. You can switch between light and dark mode in the HTML. To change the teaching depth, ask the agent to regenerate it.

## How it works

The agent reads relevant files, tests, available diffs and the conversation. It writes a structured account of the feature. The [renderer](skills/traceify/scripts/render.py) checks section references and embeds the data and [UI](skills/traceify/assets/walkthrough.html) in one HTML file.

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

[Report an issue](https://github.com/aCash9/Traceify/issues) with a small, anonymized example and the expected result. For layout issues, include your browser and screen width. Keep examples free of credentials and proprietary code.

For changes to the template or renderer, regenerate the checked-in demo and run the tests.

```sh
python3 skills/traceify/scripts/render.py skills/traceify/examples/orders.json examples/orders.html
python3 -m unittest discover -s tests -v
```

Check the affected paths in both themes and at phone width. Include screenshots for visible UI changes.

## License

[MIT](LICENSE) © 2026 Akash Srivastava
