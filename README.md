![skills](banner.png)

# Skills

Agent-agnostic skills for coding, writing, and whataver else.

## Install

Copy and paste this into your agent:

````text
Install all skills from https://github.com/AdamSpera/skills globally for yourself: run `npx -y skills add AdamSpera/skills -g --agent <your-agent-name> -y`. If it fails and Node.js is installed, fix the cause and retry once, then stop and show me the error if it still fails. If Node.js is not installed, download the repo and copy each folder in its `skills/` folder, with all its files, into your global skills folder. Then check that each skill has a `SKILL.md`, and tell me what you installed, where, and if I need a new session.
````

## Content

| Skill | Does | Credit |
|---|---|---|
| `coding` | Writes and reviews code in any language or area, with small, complete changes, few dependencies, real tests, and few comments. | Based on [forrestchang/andrej-karpathy-skills](https://github.com/forrestchang/andrej-karpathy-skills), [DietrichGebert/ponytail](https://github.com/DietrichGebert/ponytail), and [mattpocock/skills](https://github.com/mattpocock/skills). Includes [GoogleChrome/modern-web-guidance](https://github.com/GoogleChrome/modern-web-guidance) for web work. |
| `ui` | Designs, builds, and reviews interfaces for any platform, with plain styles and clear text. | Based on [birep's LLM UI smells](https://gist.github.com/birep/bb865b2799d3f86d55fde62d7911afbb) and [cyxzdev/Uncodixfy](https://github.com/cyxzdev/Uncodixfy) |
| `writing` | Writes plain, direct text, with guides for READMEs, commit messages, pull requests, and procedures. | Based on [Conventional Commits](https://www.conventionalcommits.org), [Google's CL descriptions](https://google.github.io/eng-practices/review/developer/cl-descriptions.html), and [poteto](https://github.com/poteto) |
| `unslop` | Removes AI tells from a draft, and can shorten, tighten, or suggest alternatives. | Based on [blader/humanizer](https://github.com/blader/humanizer), [raine/draftmux](https://github.com/raine/draftmux), and [cursor/pstack](https://github.com/cursor/plugins/tree/main/pstack/skills/unslop) via [Brey Rivera](https://github.com/breyr/skills) |

## Contributing

Maintained by [Adam Spera](https://github.com/adamspera), with contributions from [Brey Rivera](https://github.com/breyr). Skills based on other creators' work are credited in the table above.