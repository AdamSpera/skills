# Pull requests

## Title

Use the commit format from [commits.md](commits.md). With a squash merge, the title becomes the commit.

## Small change

A small change has one purpose and changes about 20 lines or fewer. Write one or two sentences that state the problem and the fix. Then add two or three bullets, with no headings. Make the last bullet say how you tested it, or that you did not.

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
