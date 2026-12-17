# Skills

Skills I use with [Claude Code](https://code.claude.com/docs/en/skills).

| Skill | What it does |
| --- | --- |
| [second-pass](skills/second-pass/SKILL.md) | Keeps code as simple as the job needs, while building and when cleaning up afterwards. Does the work, then stops. |

## Install

Clone the repository and link the skill you want:

```bash
git clone https://github.com/pratijayguha/skills.git
mkdir -p ~/.claude/skills
ln -s "$PWD/skills/skills/second-pass" ~/.claude/skills/second-pass
```

Claude loads it by itself when you build or change something. To clean up finished work, type `/second-pass`, with a path, a starting commit, or both if you like:

```
/second-pass
/second-pass ~/code/my-project
/second-pass since v1.2
```

Cleanup works best in the session that built the code, while Claude still knows which shortcuts it took. The result is left on its own branch for you to merge.

## second-pass or /simplify?

Claude Code's built-in `/simplify` cleans up the code you just changed. `second-pass` can cover a whole project or session, and it also guides new work. It makes small fixes itself, and it doesn't build machinery for a problem that a message and a manual rerun would solve.

## License

[MIT](LICENSE)
