---
name: hex
description: Reads Hex meeting transcripts, live or finished, with a bundled script. Finds where Hex saves them, lists recorded meetings, searches them, and follows a call that is still being recorded. Not for calendars or scheduling. Use when the user mentions Hex, a transcript, a meeting or call recording, "what did they just say", "I'm on a call", "check the transcript", or last week's meeting, and also when you need context from a meeting to answer well.
metadata:
  source: https://github.com/AdamSpera/skills/tree/main/skills/hex
---

# hex

Hex records calls and saves a transcript of each one. Use these defaults with judgment.

## How Hex stores transcripts

Hex keeps two copies of each meeting:

- **Internal folder.** Written live during the call. Holds the raw transcript, a manifest, and audio. This is the only copy of a call that is still running.
- **Export folder.** One Markdown file per meeting, written when the call ends. The user sets this folder in Hex. It also holds Hex's summary.

Do not assume paths. The script finds both.

## Use the script

Run `python3 <skill folder>/scripts/hex.py --help` once. Do not read its source.

| Need | Command |
|---|---|
| Where the transcripts are, and is a call live | `info` |
| What meetings exist | `list` (`--internal`, `--exports`, `-n N`) |
| Read one meeting | `show <id, title text, file name, or path>` |
| Find a topic across meetings | `search "<text>"` |
| Follow the current call | `live` |

`show` prints the export with its summary. Add `--internal` for the raw copy.

### Past meetings

1. `info`, then `list` or `search`.
2. `show` the best match. Use the meeting ID from `list` when titles look alike.
3. Answer from the text. Say which meeting you used.

### The current call

1. Run `live` before you answer each message. It prints only lines you have not seen.
2. "(nothing new)" means nobody said anything. Do not bring up the call, unless the user asks if there is news. Then say there is none.
3. Use `live --all` or `show live` to catch up, `--since N` for the last N minutes, and `--peek` to read without moving the cursor.
4. `live` does not repeat old lines, so keep a short summary of the call in the chat.
5. If it says there is no live call, switch to the past-meetings steps.

## Read transcripts with care

- Speech-to-text makes mistakes, mostly on product names, acronyms, and numbers. If a term looks wrong, say so and check it against configs, screenshots, or the user.
- Live lines only say ME (the user's microphone) or THEM (everyone else). Names appear only in the export.
- Titles can be wrong or generic. Match on the content if the title fails.

## Without the script

Use this when Python is missing or the script fails. Find the facts by looking:

1. Find the Hex data folder in the OS app-data location (for example, the user's Application Support, `%APPDATA%`, or `~/.local/share`). Look for a folder named for Hex that contains `settings.json` and a `meetings` folder.
2. Read `settings.json` for the meetings export folder setting. That is the export folder.
3. Each folder in `meetings` is one meeting. Its `manifest.json` has the title, status, start time, and for a finished meeting the path of its export file. Status "recording" means the call is live.
4. For a live call, read the newest `transcript.*ndjson` in that folder. Each line is JSON with a source (microphone or system), times in milliseconds, and text. Join short lines from the same source into sentences.
5. For a finished meeting, read the export Markdown, or `transcript.md` in the meeting folder.

Say that you used this route. Windows and Linux layouts are unverified, so confirm what you find.

## Before you finish

- Live call: read only the new lines from `live`. Do not re-check anything else.
- Past meeting: confirm it is the right meeting, and say which one you used.
