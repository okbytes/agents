# agents

Cold storage for my agent skills, plus a default `AGENTS.md` to start new machines from. There's no installer: copy what you need, or point an agent here and ask what's missing.

- `AGENTS.md`: baseline instructions for every agent
- `<name>/SKILL.md`: one skill per folder, along with any files it uses
- `opencode/`: versions that only work in OpenCode. Right now that's `swarm`, which needs Code Mode with `experimental.codemode_agents` set to `true` in `opencode.json`. Install it instead of the root `swarm`, not alongside it.
- `t3/`: skills that need T3 Code. `teammates` lets you bring in another model by name. Swap in your own names, models, and Codex accounts; `codex-1` and `codex-2` are placeholders.

Eight of these come from Kit Langton's [skills.kitlangton.com](https://skills.kitlangton.com), adapted to work with any agent: `api-design`, `catch-up`, `decisions`, `effect`, `first-principles`, `pr-brief`, `simplify`, and `swarm`.

## Setting up a machine

`~/.agents` is home base. Copy `AGENTS.md` to `~/.agents/AGENTS.md` and the skill folders you want to `~/.agents/skills/`. If either is already there, compare before replacing: machines add their own instructions and skills.

Then point each agent at it:

| Agent | Instructions: link to `~/.agents/AGENTS.md` | Skills |
| --- | --- | --- |
| Claude Code | `~/.claude/CLAUDE.md` | Link each skill into `~/.claude/skills/` |
| Codex | `~/.codex/AGENTS.md`, and the same in any other Codex home | Reads `~/.agents/skills` |
| OpenCode | Reads `~/.agents/AGENTS.md` | Reads `~/.agents/skills` |
| Antigravity | `~/.gemini/config/AGENTS.md` | Reads `~/.agents/skills` |
| Antigravity in T3 Code | `AGENTS.md` in `~/.t3/userdata/providers/antigravity/<id>/config/` | Link `skills` in that folder to `~/.agents/skills` |

For example:

```sh
ln -s ~/.agents/AGENTS.md ~/.claude/CLAUDE.md
ln -s ~/.agents/skills/write-good ~/.claude/skills/write-good
```

To check a setup, start each agent and ask which instructions and skills it loaded.
