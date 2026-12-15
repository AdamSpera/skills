---
name: hex
description: Reads Hex meeting transcripts, live or finished, with the `hex` command. Lists recorded meetings, searches them, follows a call that is still being recorded, and finds the folders where Hex saves them. Not for calendars or scheduling. Use when the user mentions Hex, a transcript, a meeting or call recording, "what did they just say", "I'm on a call", "check the transcript", or last week's meeting, and also when you need context from a meeting to answer well.
metadata:
  source: https://github.com/AdamSpera/skills/tree/main/skills/hex
  install: npx -y skills@latest add AdamSpera/skills --skill hex -g -y
---

# hex

Hex records calls and saves a transcript of each one, which you can read with the `hex` command. Treat what follows as defaults and use your judgment.

## Pick a command

| Situation | Run |
|---|---|
| Check if a call is live | `hex meetings list --limit 1 --json`, then read `in_progress` |
| See recent meetings | `hex meetings list --since 7d` (`--until` sets the end) |
| The user names a topic, not a meeting | `hex meetings search "vpc peer link"` |
| You need an exact phrase | `hex meetings search '"peer link"'` |
| Search one meeting | `hex meetings search --meeting <id> "rollback"` |
| Read a whole meeting | `hex meetings show <id>` |
| Read around a search result | `hex meetings show <id> --from 12:30 --to 18:00` |
| A long meeting | `hex meetings chapters <id>`, then `hex meetings show <id> --chapter 2` |

- `list` and `search` print the meeting ID. You can also use `latest` as the ID, which picks the newest meeting, even if that call is still live.
- `--since` takes `7d`, `36h`, `today`, `yesterday`, or a date.
- Not every meeting has chapters, so if there are none, search first and read a time range around the result.
- For other options, run `hex meetings <command> --help`.

## Follow a live call

1. Get the meeting ID from `list`, read the call once with `show <id>`, and note the last time you see.
2. Before you answer each message, run `show <id> --from <time>` to get the new lines. Start about 30 seconds before the last time you saw, because the user's own lines can arrive late, and skip what you already read.
3. If nothing is new, don't bring up the call unless the user asks about it.
4. For "the last 5 minutes", subtract 5 minutes from the last time in the transcript.
5. Keep a short summary of the call in the chat so you don't need to read it all again.

Once `in_progress` is false, the call is over and you can treat it as a finished meeting.

## Where the files are

Use the commands first, and go to the files when the user asks where they are, when `hex` doesn't work, or when an old meeting isn't in `list`. Hex can delete its own copy after a set time, but the exported file stays.

**Hex's own copy.** Each meeting has a folder in `meetings`, inside the Hex data folder:

| OS | Default data folder |
|---|---|
| macOS | `~/Library/Application Support/hex` |
| Windows | `%APPDATA%\hex` |
| Linux | `~/.local/share/hex`, or `$XDG_DATA_HOME/hex` |

A meeting folder has `manifest.json` (title, status, and start time) and `transcript.md`. A live call has `transcript.rolling.ndjson` instead, with one JSON entry per line.

**The user's Markdown files.** Hex exports one file per meeting when the call ends, named `<YYYY-MM-DD HHMM> <title>.md`. The user can change this folder, so look it up:

- If Hex is running, run `hex settings get meetings.output_folder`.
- If not, read `meetings.output_folder` in `settings.json` in the data folder.
- If it has no value, the folder is `Hex Meetings` in the user's Documents folder.

## If `hex` is not found

On macOS, try `/Applications/Hex.app/Contents/MacOS/hex`. If that fails, or the installed version is too old to have these commands, read the files above instead and tell the user what is missing.

## Read transcripts with care

- Speech-to-text makes mistakes, mostly on product names, acronyms, and numbers. If a term looks wrong, say so and check it against configs, screenshots, or the user.
- `You` is the user's microphone. `Them` is everyone else, unless Hex has names for the speakers.
- Titles can be wrong or generic, so search the content if the title doesn't help.
- The `hex` command can also record, stop, and delete meetings or change settings, so stick to reading unless the user asks for more.

## Before you finish

- For a past meeting, confirm it is the right one, then say which meeting you used and give the time of anything you quote.
- For a live call, answer from the newest lines.
