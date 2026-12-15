---
name: create-skill
description: Creates and improves agent skills (SKILL.md files) that are short, flexible, and plain. Researches the user's source and widely used skills, writes in a minimal style, and edits the draft until it reads like a person wrote it. Use when the user wants to create, write, rewrite, review, or test a skill, a SKILL.md, or other agent instructions.
metadata:
  source: https://github.com/AdamSpera/skills/tree/main/skills/create-skill
  install: npx -y skills@latest add AdamSpera/skills --skill create-skill -g -y
  related: AdamSpera/skills/coding, AdamSpera/skills/writing
---

# create-skill

Treat these as defaults and use your judgment when the skill or the user needs something else. A small skill needs less.

## What a good skill is

- It tells the agent what it would miss without help, and leaves out what the model already knows.
- It is as short as the job allows. The user's existing skills are the best size guide, but if there are none, most skills fit in under 100 lines.
- It gives defaults that the agent decides how to use, rather than a fixed process.
- It explains a rule when the reason is not clear, because a reason works better than all-caps MUST or NEVER.
- It needs few or no dependencies. Plain Markdown is best, and a script is a last resort (see Scripts).
- It works in any agent, not only one tool, model, or install path.
- It does not hard-code values that the agent can find or check, such as addresses, versions, or colors.
- It lets the agent make a sensible choice, and ask only when two readings of the request give different results.

When the user asks for a strict rule, write it strictly, because these defaults guide your choices and never override the user.

## Research first

A good default, in about this order:

- Read the source that the user gives you, such as a gist, a repo, a skill, or a doc, and treat it as the main one.
- Read the user's own work, including their skills, recent READMEs, and any voice profile, and match what they already do.
- Search the web for widely used skills that do the same job, from developers and teams with many installs or stars. Read their files, not only their READMEs.
- For each skill, note its size, license, scripts, network calls, telemetry, and the other skills it needs.
- Take the parts that change what the agent does, and leave out frameworks, ceremony, and one author's taste.

More sources do not mean a longer skill, so add an idea only if it earns its line. Keep a list of sources for the credits.

If the scope is clear, draft in the same reply, and say in a few lines what you took and what you left out.

## Write it

### Frontmatter

- `name`: lowercase kebab-case, the same as the folder.
- `description`: third person. Say what the skill does, then "Use when..." with the words that a user types. Spend time on it, because the description decides when the skill loads, and make it a little pushy, since agents use skills less often than they should.
- Match other fields that the user's skills use, such as `metadata.source` with the skill's URL in the repo, `metadata.install` with the command that installs only that skill, and `metadata.related` with the skills it works with, such as `<owner>/<repo>/<skill>`. Keep the install command out of the body, because the agent reads the body each time the skill loads.

### Body

The user's existing skills show the layout to follow. If there are none, this works well:

- Start with `# <name>` and a line that tells the agent to treat what follows as defaults and use its judgment.
- Use short `##` sections that each name a topic, with the most important defaults first.
- Use bullets for defaults, a numbered list when the order matters, and a table for modes or options.
- Use one term for one thing, and keep the user's terms and standard technical terms.
- Write in connected sentences: join a rule with its reason or its exception, because the agent copies the style of the skill that it reads.
- Give one default and one way out, not a list of choices.
- Show a format with a short example, because an example teaches style better than a description.
- Refer to other skills by their job, not their name: "if a writing skill is installed, use it". That way it works with other people's skills too. Link to them instead of copying their content.
- End with a short "Before you finish" section: what to check and what to report.

### Files

- Use one file when you can, and split only when the skill has separate jobs that the agent does not need at the same time.
- After a split, keep the shared defaults in `SKILL.md` and link each other file from a table that says when to read it. Keep links one level deep.
- For a skill that someone else maintains, add a placeholder that tells the agent to install the real skill from its own repo.
- Leave out READMEs, changelogs, and other extra files in the skill folder.

### Install

- Make the skill work when someone installs it globally with `npx skills`, so it must not depend on a repo checkout or the current folder.
- If a script needs a venv, a cache, or a place for output, use `~/.skill-cache/<skill-name>/`. Keep the skill folder itself read-only.
- Run scripts from the global install path, with the tools from the cache folder:

      ~/.skill-cache/example-skill/.venv/bin/python3.12 ~/.agents/skills/example-skill/scripts/myscript.py

- The global skills folder differs between agents, so use the folder where the skill is installed.

## Scripts

A script is a last resort, because the agent's own tools, such as its shell, file reads, and web fetch, do most jobs well. Someone must test a script, update it, and keep it working, so count that cost as bloat and add one only when it clearly pays for itself:

- The user asks for one.
- The agent would otherwise read something huge, such as an 80 MB schema.
- The agent would repeat many fragile steps, or the job needs an exact result each time.

If you can say it in a few lines of `SKILL.md`, say it there instead. When a script is worth it, keep it as small as the job allows and solve only the problems that you saw.

### Make it easy for the agent

- Start with a top docstring that is the manual. Pass it to argparse as the description so `--help` prints it, and print it when there are no arguments too.
- In `SKILL.md`, tell the agent to run the script with `--help` and not to read its source.
- Print compact output to stdout: one line per item, tab separated, with a `#` header line, so the agent can grep for the answer instead of reading everything.
- Keep output small by giving a list view and a one-item view. Refuse very large output to a terminal unless it is redirected or `--force` is set.
- On bad input, list the valid choices, such as the keys that exist at that level.
- Send errors and notes to stderr, as `error: ...` or `note: ...`. On an error, exit 1 with nothing on stdout.
- Take input from flags and environment variables, because an agent cannot answer a prompt. Prompt only as a fallback for a person.
- Cache downloads in the cache folder, with `--refresh` to rebuild and `--where` to print the path, and print a note when the cache is old.
- Write nothing else to disk. Print the result and let the caller redirect it.

### Dependencies

- Use the standard library first, because most fetch, parse, and flatten jobs need nothing else.
- Wrap a tool that is already installed, such as `terraform` or `ansible-doc`, before you add a package.
- If a package saves real work, put its venv in the cache folder. On its first run, the script can create the venv, print a note on stderr, and run itself again with the venv. A single-file script can also declare its packages inline and run with `uv run`.
- Name the dependencies and the lowest Python version in the docstring.

### Top docstring

This shape works well. Use real commands that work as written:

```python
#!/usr/bin/env python3
"""Browse the netascode JSON schema one node at a time.

    python3 fetch_netascode_schema.py --list
    python3 fetch_netascode_schema.py --tech nxos.devices
    python3 fetch_netascode_schema.py --tech nxos.devices --flat > out.tsv

Output is tab separated, one line per key: name, type, req|opt, description.
The schema is downloaded once to ~/.skill-cache/nac/. --refresh downloads
it again, and --where prints the folder. Nothing else is written.
Errors go to stderr with exit 1. Standard library only, Python 3.8+.
"""
```

## Edit passes

These passes work well on a draft, in this order:

1. **Writing.** If a writing skill is installed, use it. Put the point first, and cut what the agent already knows.
2. **Plain language.** Use the active voice and the present tense, and write instructions as commands. Pick common words, and keep the exact meaning of "must", "only", and "may". In a numbered procedure, give each step one action.
3. **Unslop.** If an installed skill removes AI tells, use it. A writing skill often does this too, but if none does, remove them yourself.
4. **Cadence.** Read the draft aloud. If it sounds like one short sentence after another, join the ones that belong together, even if that adds a few words.

A short script can help by counting em dashes, emoji, lines, words, and runs of three or more short sentences outside code.

## Test, when the user asks

Test only when the user asks for it. This is a good default:

- Check that the skill loads when it should. Give fresh agents the installed skill descriptions and a mix of requests, where some should load it and some should not.
- Write 3 to 6 cases from real use, and include traps: a request that conflicts with itself, a wrong obvious answer, or a task that invites extra work.
- Write hidden checks that the agents cannot see.
- Run fresh sub-agents in parallel, each in its own folder. Give each case to one agent with the skill and one without it, and use the same input for both.
- Score each run with the hidden checks, then read the outputs too and compare their length.
- Fix the skill, then run a second round on the failures, or on harder cases if everything passed.

Report a table first:

| Case | Check | Without skill | With skill |
|---|---|---|---|
| Dictation to prompt | Applies "wait, no" corrections | Pass | Pass |
| Dictation to prompt | Adds no new rules | Fail: added two | Pass |

Then give the main differences with examples, and the fixes. Say what the test does not show: few runs, one model, cases that you wrote, or agents that saw the user's memory.

## Before you finish

- Read the skill as the agent that loads it, and remove each line that does not change what the agent does.
- Check that it guides the agent and does not box it in.
- Check each link, command, and path.
- Give the skill to the user as `<name>.md`, unless they ask for a `SKILL.md` in a folder, and say where it goes, such as `skills/<name>/SKILL.md`.
- In a skills repo, add a README row with a credit for each source. If a writing skill is installed, use it for the commit. Push only after the user reviews it.
- In your reply, give the line and word count, what you took from each source, and what you left out.
