# Skills

Skills I use with [Claude Code](https://code.claude.com/docs/en/skills).

| Skill | What it does |
| --- | --- |
| [second-pass](skills/second-pass/SKILL.md) | Goes back over a finished body of work and makes it as simple as it can be without changing what it does. |

## Install

Clone the repository and link the skill you want:

```bash
git clone https://github.com/pratijayguha/skills.git
mkdir -p ~/.claude/skills
ln -s "$PWD/skills/skills/second-pass" ~/.claude/skills/second-pass
```

Then type `/second-pass` in Claude Code, or ask for it in your own words. You can add a path, a starting commit, or both:

```
/second-pass
/second-pass ~/code/my-project
/second-pass since v1.2
```

It is best run in the session that built the code, while Claude still knows which shortcuts it took.

## second-pass or /simplify?

Claude Code's built-in `/simplify` cleans up the code you just changed. `second-pass` covers a whole project or session. It also looks for leftovers, dead code and lists that should agree, and it compares the old and new versions before reporting.
