# Pull requests

## Title

Use the commit format from [commits.md](commits.md). With a squash merge, the title becomes the commit.

## Small change

For a small change, explain the problem and the fix in a short paragraph. Use bullets if there are separate changes to scan. Report the result and any limits on test coverage in the same sentence. If you skipped testing, say so.

````markdown
Reopening a draft after switching inboxes changed the sending account. The composer now uses the account saved with the draft and falls back to the current inbox for older drafts that don't have one.

Both cases passed in the simulator, but I haven't tested them on a device yet.
````

When the change has several rules, list them separately.

````markdown
The price API drops about 1 in 200 requests with a connection reset, and each drop fails the whole order.

- Retry `URLError`, timeouts, and 5xx up to 3 times, waiting 0.5s, then 1s
- Raise a 4xx at once, because the same request fails again
- `python3 -m pytest -q`: 6 passed
````

## Larger change

Use these three sections:

| Section | Write |
|---|---|
| `## Summary` | One paragraph: the problem, why it matters, and why this fix. No bullets. |
| `## Changes` | Bullets that start with a verb. Say what changed and why it is safe. Leave out a list of files. |
| `## Testing` | Bullets with each command or check and its result, such as "`pytest -q`: 6 passed". Say what you did not test. |

Add `## Scope`, `## Tradeoffs`, `## Risk`, `## Rollback`, or `## Follow-ups` when they apply. Add a screenshot for a change to a UI.

- Put paths, names, and commands in backticks.
- End with the last section, with no sign-off or checklist.
- Before you open the pull request, compare the description with the final diff.

````markdown
## Summary

The price API drops about 1 in 200 requests with a connection reset, and each drop fails the whole order. Most drops clear on a second try, so a short retry fixes the failures without a change to the callers.

## Changes

- Retry `URLError`, `TimeoutError`, and HTTP 5xx in `fetch_price` up to 3 times, waiting 0.5s, then 1s
- Raise HTTP 4xx at once, because a 404 for an unknown SKU fails the same way on each try
- Keep the 5s timeout on each try, and raise the original error after the last one, so callers see the same exceptions
- Add `tests/test_pricing.py` with a fake `urlopen` and `time.sleep`, so the tests make no network calls and do not wait

## Testing

- `python3 -m pytest -q`: 6 passed, 0 failed
- The new tests failed before the change and pass after it
- Not tested against the live price API

## Tradeoffs

- The worst case goes from 5s to about 16s, because each try keeps its 5s timeout
````
