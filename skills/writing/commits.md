# Commit messages

Use this format for drafts, revisions, and actual commits. Follow a different format only if the user, a local `AGENTS.md`, or a more specific project skill explicitly asks for one. Use `git log` for context only.

Write one line in the Conventional Commits format:

    <type>(<scope>): <what the change does>

- Use a standard type: `feat`, `fix`, `docs`, `refactor`, `test`, `perf`, `build`, `ci`, `chore`, or `revert`.
- Add a scope when the change is in one area, such as a skill, a module, or a package.
- After the colon, write in lowercase. Start with a verb, such as "add", "fix", or "remove".
- Say what the change does, with enough detail to find it in the log later.
- Aim for about 72 characters. Go up to about 100 when the extra words say what changed.
- End without a period. Put the reason in the pull request, not in a commit body.
- For a breaking change, put `!` before the colon.
- Put two unrelated changes in two commits.

```
feat(coding): add coding skill for small changes, few dependencies, and real tests
fix(pricing): retry fetch_price on network errors and 5xx, fail at once on 4xx
docs(readme): add the coding skill to the skills table
refactor(cli): move item parsing into parse_item and reuse it in report
feat(api)!: remove the v1 price endpoint
```
