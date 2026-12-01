---
name: modern-web-guidance
description: Placeholder for the Chrome team's modern-web-guidance skill. Use for any HTML, CSS or client-side JS task (layout, dialogs, popovers, forms, accessibility, performance, Core Web Vitals, view transitions, container queries). Installs the real skill, then follows it.
---

# modern-web-guidance (installer)

This is a placeholder. The real skill is [GoogleChrome/modern-web-guidance](https://github.com/GoogleChrome/modern-web-guidance). Install it from its own repo so it stays up to date.

1. Tell the user the real skill is not installed yet, and ask to install it.
2. Find the scope. If this file is under the home directory (for example `~/.claude/skills` or `~/.agents/skills`), add `-g`. Otherwise install at project level.
3. Run this. After `--agent`, name every agent that has a skills folder in that scope (for example `claude-code` for `.claude/skills`, `opencode` for `.agents/skills`):

       npx -y skills add GoogleChrome/modern-web-guidance --skill modern-web-guidance --agent <agents> -y

   The install replaces this placeholder in each folder it writes to, because the skill has the same name.
4. Remove any placeholder that is left, so only the real skill is present. Find copies with:

       grep -rl "Placeholder for the Chrome team" .claude .agents ~/.claude ~/.agents 2>/dev/null

   For each copy:
   - If it is in the other scope from step 3, remove it with `npx -y skills remove modern-web-guidance -y`. Add `-g` if the copy is under the home directory. A remove only affects its own scope, so the real skill stays.
   - If it is in the same scope, run step 3 again and name that folder's agent.

   Never remove in the scope where you installed the real skill. Repeat the search until it finds nothing.
5. Most agents load new skills only in a new session. Read the real skill's `SKILL.md` now and follow it for the current task.
