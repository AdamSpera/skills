# Web

For HTML, CSS, and browser JavaScript, use the modern-web-guidance skill from the Chrome team: [GoogleChrome/modern-web-guidance](https://github.com/GoogleChrome/modern-web-guidance).

- If it is installed, load it and follow it.
- If it is not installed, tell the user in one line that it exists and how to install it. Then continue without it. Install it only if the user asks.

To install it, run this. Add `-g` if the coding skill is under the home folder. After `--agent`, name each agent that has a skills folder in that scope, such as `claude-code` or `opencode`:

    npx -y skills add GoogleChrome/modern-web-guidance --skill modern-web-guidance --agent <agents> -y
