# READMEs

## Default: minimal

Start with this. Add to it when the reader needs more.

````markdown
# <repo-name>

<One sentence that says what it is.>

    <the command that a new user runs first>
````

- Use the repo name as the H1. Spell it the same as the repo.
- Say what the repo is or does. Leave out how good it is.
- Put the first command under the first sentence. If setup must come first, list it under a heading after the command.
- Stop when a new user can get from a clean clone to a working result with only this text.

## When the reader needs more

Add the parts that the repo needs:

| The repo has | Add |
|---|---|
| Several commands, scripts, or settings | A table with short headers, such as `Command \| Does` or `Key \| Use \| Default` |
| Several top-level folders | A list of the folders, one line each, with a link to each license |
| A main task | A heading that names the task, such as "Publish a note", with the steps under it |
| A limit or a failure | One plain sentence, such as "The build stops if a file does not exist." |
| Work from other people | A credit column in the table, or one line under it |

Write steps as commands to the reader: "Run", "Add", and "Check".

## Leave out by default

- Badges, logos, and a table of contents.
- "Features", "Overview", "Introduction", and "Welcome" sections.
- A License section. Link the license file in the folder list or in one line.
- A Contributing section, unless the repo takes outside changes or lists credits.
- Requirements that the install command already handles.

## Other styles

Use one of these when the user asks for it, or when the repo clearly needs it. Each style keeps the defaults above unless it says otherwise.

| Style | Use for | Add |
|---|---|---|
| Fuller | A user who wants more detail | A list of folders, a short sample of the output, and a table of options with a `Default` column |
| Agent | A repo that an agent runs, such as scripts or skills | A first line that says who the file is for, numbered steps with the output each must show, where to stop and report, and where to get data that is not in the repo |
| Public | A repo that must attract users | A first line about the problem it solves, one screenshot or GIF with alt text, one example, and a link to the full docs |

## Edit an existing README

- Keep its structure and style. Change the parts that your task changes.
- Rewrite it to the default style when the user asks for a cleanup.
