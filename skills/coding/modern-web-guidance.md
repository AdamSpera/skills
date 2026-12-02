# Modern web guidance

For HTML, CSS, and front-end JavaScript, use the modern-web-guidance skill from the Chrome team: [GoogleChrome/modern-web-guidance](https://github.com/GoogleChrome/modern-web-guidance). Install it from its own repo, so that it stays up to date.

If the skill is already installed, use it, and stop here.

1. Tell the user that the skill is not installed, and ask to install it.
2. Find the scope. If the coding skill is under the home folder (for example `~/.claude/skills` or `~/.agents/skills`), add `-g`. If not, install at project level.
3. Run this. After `--agent`, name each agent that has a skills folder in that scope (for example `claude-code` for `.claude/skills`, `opencode` for `.agents/skills`):

       npx -y skills add GoogleChrome/modern-web-guidance --skill modern-web-guidance --agent <agents> -y

4. Most agents load a new skill in the next session. Read the new `SKILL.md` now, and follow it for the current task.
