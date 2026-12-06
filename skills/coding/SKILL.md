---
name: coding
description: Writes, edits, fixes, refactors, and reviews code in any language or area, such as web, applications, scripts, and infrastructure, with the smallest complete change, few dependencies, real tests, and few comments. Includes area guides, such as web. Use for any task that writes or changes code, adds a package, or reviews a diff.
---

# coding

Use these defaults with judgment. A small task needs less.

## Before you write

- Read the code that the task touches. Find each place the change must reach: callers, tests, fixtures, config and exports.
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

## Comments

- Write a comment only for a reason that the code cannot show: a constraint, a workaround or a decision that is not obvious. Keep it to one line.
- Put the history of a change in the commit message.
- Follow the docstring convention of the project for public interfaces.
- Keep the existing comments. Update a comment that your change makes wrong.
- Before you finish, remove comment slop: comments that repeat the code, step narration and section banners. Also remove change notes ("added X") and commented-out code.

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
| Does the change affect what a person sees, uses, or reads in an interface? | The `ui` skill, if it is installed |

## Before you report

- For a commit message, a pull request, a README change, or a note about the change, use the writing skill if it is installed.
- Run the check. Claim only what you saw pass. If you could not run it, say so.
- Read your diff. Remove abstractions with one use, duplicated logic, functions that only pass a call through, unclear names and comment slop.
- End with one or two lines: what you skipped, what you did not check, each new dependency and each risk.