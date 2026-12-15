---
name: coding
description: 'Use for any task that writes, changes, debugs, or reviews code, however small it is and whatever the language. That includes new features, bug fixes, refactors, tests, scripts, config, infrastructure as code, adding or updating a package, and reviewing a diff or pull request. It keeps each change small and complete, with few dependencies, real tests, and few comments.'
metadata:
  source: https://github.com/AdamSpera/skills/tree/main/skills/coding
  install: npx -y skills@latest add AdamSpera/skills --skill coding -g -y
  related: AdamSpera/skills/ui, AdamSpera/skills/writing
---

# coding

Use these defaults with judgment. A small task needs less.

## Before you write

- Read the code that the task touches. Find each place the change must reach: callers, tests, fixtures, config and exports.
- Check [Areas](#areas), and load each guide or skill that applies before you start.
- State your assumptions. Ask only when two readings of the task give different code.
- Know how you will prove that the change works: a test, a command or a check.

## Make the smallest complete change

Use the first option that fully works:

1. Skip what nobody asked for. Name it in one line.
2. Use code that is already in the project.
3. Use the standard library or a platform feature.
4. Use a dependency that is already installed.
5. Write the minimum new code.

- Make the solution small and the change complete. Update each caller, test and fixture that the change affects.
- Add an abstraction, option or setting only when the task needs it now.
- Write code that a reader understands at a glance. Choose it over a one-liner that needs decoding.
- For a shortcut with a known limit, add the comment `shortcut: <limit>, <when to upgrade>`.

## Never cut

Keep these when you make code smaller: validation at trust boundaries, error handling that prevents data loss, security, accessibility, and everything the user asked for. Code that you move keeps its validation and error handling.

## Edit surgically

- Make each changed line trace to the task.
- Match the style of the code around it.
- Report unrelated problems in your reply. Leave that code as it is.
- Remove imports, variables and functions that your change made unused. Mention other dead code.

## Writing

Before you write words that another person will read, load any installed writing skill, even if it's only one line and you're deep in the task. That includes commit messages, PR titles and descriptions, PR comments, review comments, replies, issues, issue comments, release notes, READMEs, docs, runbooks, and code comments. If none is installed, use these defaults:

- Comments: write one only for a reason that the code cannot show, such as a constraint, a workaround, or a decision that is not obvious. Keep it to one line. Follow the docstring convention of the project, and update each comment that your change makes wrong. Remove comments that repeat the code, step narration, section banners, change notes, and commented-out code.
- Commits: write one line in the Conventional Commits format, `<type>(<scope>): <what the change does>`. Start with a lowercase verb, keep it near 72 characters, and put unrelated changes in separate commits. Put the history of a change here, not in a comment.
- Pull requests: use the commit format for the title. In the body, state the problem and the fix in one or two sentences, then list the changes and how you tested them. Say what you did not test.
- Issues, comments, and replies: put the answer or the problem first, then the facts that support it.
- READMEs: start with one sentence that says what the repo is, then the first command that a new user runs.

## Dependencies

A dependency is code that you must trust, update and ship. Add one only when the list above ends at "write new code" and that code is large or risky.

- Confirm a new package on its registry before you install it: the correct name, a real publisher and a linked source repository. Agents invent package names that look real, and attackers register them.
- Check its health: a release in the last 12 months, a license that fits the project, no known serious vulnerabilities and few transitive dependencies.
- Install it with the package manager of the project, so that the lockfile updates. Put test and build tools in development dependencies.
- Use the API of the installed version. Check it in the docs or the types of that version.
- Remove dependencies that your change made unused.
- Name each new dependency and its reason in your reply.

## Tests

Write a test for risky logic: a branch, a parser, money, security, data writes and each bug fix. A trivial change needs no test.

- Test behavior through the public interface, so that the test survives a refactor.
- Take expected values from an independent source: a known literal, a worked example or the spec. A test that calculates the expected value the same way as the code cannot catch a bug in it.
- Mock only at system boundaries: network, time, randomness and external services. Use the real code for everything the project owns.
- See the test fail first (red). Then make it pass (green).
- Add tests to the existing suite and follow its patterns.

## Bugs

- First make a check that fails on the bug (red). Then form a theory.
- Find each caller of the code that you change. Fix the root cause once, in the shared code.
- Keep the check as a regression test.

## Areas

Check each question below, and load every guide that applies. Front-end work often needs more than one.

| Question | Load |
|---|---|
| Does the code run in a browser: HTML, CSS, or browser JavaScript? | [web.md](web.md) |
| Does the change affect what a person sees, uses, or reads in an interface? | Any installed UI skill |

## Before you report

- Run the check. Claim only what you saw pass. If you could not run it, say so.
- Read your diff. Remove abstractions with one use, duplicated logic, functions that only pass a call through, unclear names and comment slop.
- End with one or two lines: what you skipped, what you did not check, each new dependency and each risk.