![skills](banner.png)

# Skills

Agent-agnostic skills for coding, writing, and whatever else.

## Install

Copy and paste this into your agent:

````text
Install the skills from https://github.com/AdamSpera/skills globally for every coding agent on this computer. Run `env -i PATH="$PATH" HOME="$HOME" npx -y skills@latest add AdamSpera/skills -g -y`. Without the clean environment, the installer sees only the agent that runs it. If the command fails and Node.js is installed, fix the cause and try once more. If it fails again, stop and show me the error. If Node.js is not installed, download the repo. Copy each folder in its `skills/` folder into `~/.agents/skills/` and into the skills folder of each other agent you find, such as `~/.claude/skills/`. Then run `npx -y skills@latest list -g`. Tell me which skills it shows, and that they will be triggered automatically as needed.
````

## Content

| Skill | Does | Credit |
|---|---|---|
| `coding` | Writes and reviews code in any language or area, with small, complete changes, few dependencies, real tests, and few comments. | Based on [forrestchang/andrej-karpathy-skills](https://github.com/forrestchang/andrej-karpathy-skills), [DietrichGebert/ponytail](https://github.com/DietrichGebert/ponytail), and [mattpocock/skills](https://github.com/mattpocock/skills). Includes [GoogleChrome/modern-web-guidance](https://github.com/GoogleChrome/modern-web-guidance) for web work. |
| `create-skill` | Creates and improves agent skills that are short, flexible, and plain, with research, writing passes, and optional testing. | Original. Includes concepts from [ASD-STE100](https://www.asd-ste100.org) |
| `hex` | Reads Hex meeting transcripts, live or finished, so the agent can answer from a call. | Original. |
| `ui` | Designs, builds, and reviews interfaces for any platform, with plain styles and clear text. | Based on [birep's LLM UI smells](https://gist.github.com/birep/bb865b2799d3f86d55fde62d7911afbb) and [cyxzdev/Uncodixfy](https://github.com/cyxzdev/Uncodixfy) |
| `writing` | Writes plain, direct text and removes AI tells from drafts, with guides for READMEs, commit messages, pull requests, and procedures. | Based on [Conventional Commits](https://www.conventionalcommits.org), [Google's CL descriptions](https://google.github.io/eng-practices/review/developer/cl-descriptions.html), [poteto](https://github.com/poteto), [blader/humanizer](https://github.com/blader/humanizer), [raine/draftmux](https://github.com/raine/draftmux), and [cursor/pstack](https://github.com/cursor/plugins/tree/main/pstack/skills/unslop) |

## Contributing

Maintained by [Adam Spera](https://github.com/adamspera).

The skills in this repository are adapted from the original sources listed in the table above.
