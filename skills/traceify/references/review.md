# Review the implementation from the developer’s side

Use only the checks that fit the change. Trace concrete code paths before making claims. Keep the main screen short. Put the reasoning next to the step that introduced the work.

## Reconstruct the session

- Identify the requested outcome, starting state and constraints from the conversation. Use an established starting commit or earlier file contents when available. Include commits made during the session, staged and unstaged edits, and relevant new files. A clean working tree can still contain the entire session in commits.
- Group edits by behavior. For each group, map the old path to the new path, affected callers, state owner, failure behavior and checks. Account for tests, configuration, migrations, removals and partial work. Separate pre-existing edits, reverted experiments and proposals from the final implementation.
- If attribution is uncertain, say “present in the diff” or “current behavior”. Do not assign authorship or infer a baseline from the latest commit alone. Ask for a missing comparison point only if it materially changes the review.
- Reconcile the groups with the final walkthrough. Give each independent outcome its own short explanation. Never draw an arrow between unrelated changes just to fit a flowchart.

## Challenge each material decision

Start with the smallest change that could satisfy the original requirement. Compare it with the implementation under the same constraints. Which case breaks the simpler version? If none is evident, say what could be removed and what to test first. Separate the reason recorded in the session from your assessment today.

For a new library, service or abstraction, identify the specific capability used, what an existing utility could cover, and the dependency, maintenance or migration cost. Distinguish a newly introduced technology from a new use of one already in the project.

Trace extra work to its trigger and frequency. Count operations when visible. Label estimates and assumptions. Distinguish a possible bottleneck from an observed regression. Name the check that would resolve the uncertainty.

| When the change touches | Follow the work |
| --- | --- |
| Mobile UI or background work | Identify the caller, actor or dispatcher, actual blocking or CPU work, return to UI state, cancellation and stale results. Check repeated work per frame, list item or navigation. A suspend modifier alone does not locate execution. |
| API or worker | Identify the request thread or event loop, blocking calls, queue limits, timeouts, retry count and duplicate side effects. Check what stays occupied while waiting. |
| Database | Count reads and writes per request and per item. Trace transaction boundaries, connection use, competing writers, rollback, indexes and growth of retained data. |
| Cache or synchronization | Identify the source of truth, invalidation, memory use, missed updates and recovery after restart or partial failure. |
| Contract or rollout | Check old clients, callers, stored formats, default behavior, migration order and rollback. |

## Example of useful specificity

“Each refresh now performs one lookup per visible item. With 50 items, that is 50 additional calls if the loop reaches every item. The code does not establish how long those calls take. The existing batch lookup could replace the loop if it preserves missing-item handling. Compare query counts and check an item deleted during refresh.”

For a small guard clause, a single sentence about the avoided failure and a regression check may suffice. Avoid generic lists of risks.

## Evidence

Tie each important conclusion to a source location, observed output or explicit session decision. State what passed, failed or was never run, including environment limits. A proposed test is not a result. Exclude credentials and private payloads from snippets and prompts.

Useful starting points when relevant: [Android coroutine dispatch](https://developer.android.com/kotlin/coroutines/coroutines-adv), [Spring request processing](https://docs.spring.io/spring-framework/reference/web/webflux/new-framework.html), [Spring transaction propagation](https://docs.spring.io/spring-framework/reference/data-access/transaction/declarative/tx-propagation.html), [PostgreSQL isolation](https://www.postgresql.org/docs/current/transaction-iso.html). Check the project's actual framework, version and configuration.
