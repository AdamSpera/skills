# Install AdamSpera/skills

For an agent that is installing these skills on the user's computer.

## Choose the skills

List what is available:

```sh
npx -y skills@latest add AdamSpera/skills --list
```

Unless the user already said which skills they want, ask them with your question tool and allow more than one answer. If you don't have a question tool, use a numbered list in chat.

- List each skill by its exact lowercase name, with a short line on what it does.
- If the question tool has its own select all, rely on that. Otherwise, make the first option exactly "Install all AdamSpera/skills", with the description "All skills available on AdamSpera/skills will be installed locally."
- If the list doesn't fit in one question, split it.

## Install them

Install the chosen skills globally for every coding agent on the computer:

```sh
env -i PATH="$PATH" HOME="$HOME" npx -y skills@latest add AdamSpera/skills --skill <names> -g -y
```

- Keep `env -i`, because without it the installer sees only the agent that runs it.
- If the network uses a proxy or its own certificate, pass those settings through as well, such as `HTTPS_PROXY="$HTTPS_PROXY" NODE_EXTRA_CA_CERTS="$NODE_EXTRA_CA_CERTS"`.
- On Windows without a Unix shell, leave out the `env -i` part and name each agent with `-a`.
- If Node.js is not installed, download the repo and copy the chosen folders from `skills/` into `~/.agents/skills/` and the skills folder of each other agent you find, such as `~/.claude/skills/`.

Check that every chosen skill appears in the installer's output, because it skips unknown names without an error. If the install fails, fix the cause if it is clear, or stop and show the user the error.

## Report the result

Reply with exactly this, filling in the brackets and adding one row for each installed skill. Name only the agents that are on this computer, because the installer also lists agents that aren't.

```markdown
**Installed [number] skills from AdamSpera/skills**

| Skill | Use it for |
|---|---|
| `[skill]` | [a few words on what it does] |

Available in your installed agents: [agents]

The skills are used dynamically as needed, no need to tell me to use them.
```

Add a last line only when one of these applies:

- If a skill failed to install, leave it out of the table and add "Not installed: `[skill]`, because [reason]."
- If the installer's security scan rates an installed skill medium or higher, add "Security scan: [each skill and its rating]. Details: https://skills.sh/AdamSpera/skills" with no further analysis.
