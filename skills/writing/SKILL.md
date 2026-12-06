---
name: writing
description: 'Plain, direct writing for text that people read: commit messages, pull requests, READMEs, runbooks, MOPs, and other procedures, plus emails, chat or Slack messages, and summaries. Use it each time you write one, also in the middle of a coding task: before every git commit, including "commit this" or "save my work", when you draft or open a PR, when you update a README after a change, and when the user asks for a note or a message. Use it even when the user does not name the format.'
---

# writing

Use these defaults with judgment. Change them when the task or the reader needs something else. Short text needs less.

## Write for the reader

- Write for a person. An agent can read the same text.
- Know what the reader needs to do after they read it. Write what helps them do it.
- Put the point first: the answer, the decision, or the request. Put the context after it.

## Sentences

- Put one idea in each sentence. Keep most sentences under 20 words.
- Use the active voice. Name who does the action.
- Use common words. Write "use", not "utilize".
- Keep a term after you choose it. A new word makes the reader think of a new thing.
- Give a fact, a number, or an example in place of an adjective.
- Mix short and long sentences.
- Use the Oxford comma: "A, B, and C".

## Format

- Use a table to compare items or to list options.
- Use a numbered list for steps, a bulleted list for items to scan, and prose for the rest.
- Use sentence case for headings. Make each heading name a task or a topic.
- Put commands, paths, keys, and values in backticks.
- Use bold only for text that the reader must not miss.
- Never use emoji.

## Cut

- Remove what the reader already knows, unless it helps to explain or teach.
- Remove text that repeats other text, the code, or the output.
- Remove text that sells. Say what the thing does.

## Voice

The default voice is plain, direct, and calm.

- Write like a colleague who explains well. Be warm, and keep the tone level.
- A short line of personality is good, such as "Now for the fun part." Use it rarely.
- When the user gives you their draft, keep their words and their stories. Fix the grammar, the order, and the length.
- In a draft message to a person, start with their name. State the position and the facts that matter. Answer each question, then stop.
- If the user has a voice profile, such as a `VOICE.md` file, follow it before these defaults. If the user has earlier writing, match its voice.

## Document types

| To write | Read |
|---|---|
| A README | [readme.md](readme.md) |
| A commit message | [commits.md](commits.md) |
| A pull request | [prs.md](prs.md) |
| A MOP, runbook, or other procedure | [procedures.md](procedures.md) |

## Before you finish

- Check each command, path, value, and expected result against the code or the system. Fix or remove what you cannot confirm.
- Run the commands that you can. In your reply, say which commands you did not run.
- Read the text as the reader. Remove each line that does not help them.
- For text inside an interface, such as labels, buttons, and empty states, also use the `ui` skill if it is installed.
- If the [unslop](https://raw.githubusercontent.com/AdamSpera/skills/refs/heads/main/skills/unslop/SKILL.md) skill is installed, use it on the prose.
